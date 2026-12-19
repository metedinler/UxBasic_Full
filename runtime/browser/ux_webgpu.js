import { ux } from "./ux_runtime.js";

function assertWebGPU() {
  if (!navigator.gpu) throw new Error("WebGPU desteklenmiyor. Canvas2D/WebGL fallback kullanılmalı.");
}

ux.webgpu = {
  adapter: null,
  device: null,
  context: null,
  format: null,
  canvas: null,
  ready: false,

  async init(canvas = null, options = {}) {
    assertWebGPU();
    const target = canvas || (!ux.ctx && (ux.canvas || document.getElementById("ux-canvas"))) ||
      document.createElement("canvas");
    const context = target.getContext("webgpu");
    if (!context) throw new Error("UXB_WEBGPU_CONTEXT_UNAVAILABLE");
    const adapter = await navigator.gpu.requestAdapter({powerPreference: options.powerPreference || "high-performance"});
    if (!adapter) throw new Error("WebGPU adapter bulunamadı");
    const format = navigator.gpu.getPreferredCanvasFormat();
    const device = await adapter.requestDevice({requiredFeatures: options.requiredFeatures || []});
    try {
      context.configure({device, format, alphaMode: "premultiplied"});
      if (!target.parentNode) document.body.appendChild(target);
    } catch (error) {
      device.destroy();
      throw error;
    }
    this.device?.destroy();
    Object.assign(this, {adapter, device, context, format, canvas: target, ready: true});
    device.lost.then(() => { if (this.device === device) this.ready = false; });
    return this;
  },

  async ensure() {
    if (!this.ready) {
      this.pending ??= this.init().finally(() => { this.pending = null; });
      await this.pending;
    }
    return this;
  },

  createBuffer(data, usage) {
    const arr = data instanceof ArrayBuffer ? new Uint8Array(data) : data;
    const size = Math.ceil(arr.byteLength / 4) * 4;
    const buffer = this.device.createBuffer({size, usage, mappedAtCreation: true});
    try {
      const dst = new Uint8Array(buffer.getMappedRange());
      dst.set(new Uint8Array(arr.buffer, arr.byteOffset, arr.byteLength));
      buffer.unmap();
      return buffer;
    } catch (error) {
      buffer.destroy();
      throw error;
    }
  },

  async clear(r = 0, g = 0, b = 0, a = 1) {
    await this.ensure();
    const encoder = this.device.createCommandEncoder();
    const view = this.context.getCurrentTexture().createView();
    const pass = encoder.beginRenderPass({colorAttachments: [{view, clearValue: {r,g,b,a}, loadOp: "clear", storeOp: "store"}]});
    pass.end();
    this.device.queue.submit([encoder.finish()]);
  },

  async computeVectorAdd(a, b) {
    if (a.length !== b.length) throw new Error("computeVectorAdd length mismatch");
    const n = a.length;
    if (n === 0) return [];
    await this.ensure();
    const {limits} = this.device;
    const bytes = n * Float32Array.BYTES_PER_ELEMENT;
    if (!Number.isSafeInteger(n) || n < 0 || bytes > limits.maxStorageBufferBindingSize ||
        bytes > limits.maxBufferSize || Math.ceil(n / 64) > limits.maxComputeWorkgroupsPerDimension) {
      throw new RangeError("UXB_WEBGPU_VECTOR_SIZE");
    }
    const usage = GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST | GPUBufferUsage.COPY_SRC;
    let bufA, bufB, bufOut, read;
    try {
      bufA = this.createBuffer(new Float32Array(a), usage);
      bufB = this.createBuffer(new Float32Array(b), usage);
      bufOut = this.device.createBuffer({size: bytes, usage});
      read = this.device.createBuffer({size: bytes, usage: GPUBufferUsage.COPY_DST | GPUBufferUsage.MAP_READ});
      const shader = this.device.createShaderModule({code: `
        @group(0) @binding(0) var<storage, read> a: array<f32>;
        @group(0) @binding(1) var<storage, read> b: array<f32>;
        @group(0) @binding(2) var<storage, read_write> out: array<f32>;
        @compute @workgroup_size(64)
        fn main(@builtin(global_invocation_id) gid: vec3<u32>) {
          let i = gid.x;
          if (i < ${n}u) { out[i] = a[i] + b[i]; }
        }`});
      const pipeline = this.device.createComputePipeline({layout: "auto", compute: {module: shader, entryPoint: "main"}});
      const bind = this.device.createBindGroup({layout: pipeline.getBindGroupLayout(0), entries: [
        {binding: 0, resource: {buffer: bufA}}, {binding: 1, resource: {buffer: bufB}}, {binding: 2, resource: {buffer: bufOut}}
      ]});
      const encoder = this.device.createCommandEncoder();
      const pass = encoder.beginComputePass();
      pass.setPipeline(pipeline); pass.setBindGroup(0, bind); pass.dispatchWorkgroups(Math.ceil(n / 64)); pass.end();
      encoder.copyBufferToBuffer(bufOut, 0, read, 0, bytes);
      this.device.queue.submit([encoder.finish()]);
      await read.mapAsync(GPUMapMode.READ);
      return Array.from(new Float32Array(read.getMappedRange()));
    } finally {
      read?.destroy();
      bufOut?.destroy();
      bufB?.destroy();
      bufA?.destroy();
    }
  },

  async drawRects(rects) {
    await this.ensure();
    // Professional fallback policy: for now use Canvas2D for text/rect batching if WebGPU renderer is not specialized.
    // This keeps behavior correct while WebGPU remains available for compute-heavy paths.
    if (!ux.ctx) ux.screen(this.canvas.width || 800, this.canvas.height || 600);
    for (const r of rects) ux.fillRect(r.x, r.y, r.w, r.h);
  }
};

ux.gpuAvailable = () => !!navigator.gpu;
ux.gpuInit = (...a) => ux.webgpu.init(...a);
ux.gpuClear = (...a) => ux.webgpu.clear(...a);
ux.gpuVectorAdd = (...a) => ux.webgpu.computeVectorAdd(...a);
