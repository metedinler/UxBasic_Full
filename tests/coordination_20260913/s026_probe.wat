(module
  (import "ux" "host_call4" (func $uxb_host_call4 (param i32 i32 i32 i32 i32) (result i32)))
  (import "ux" "host_call16" (func $uxb_host_call16 (param i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32) (result i32)))
  (import "ux" "print_i32" (func $ux_print_i32 (param i32)))
  (import "ux" "print_f64" (func $ux_print_f64 (param f64)))
  (memory $memory 17)
  (export "memory" (memory $memory))
  (func $uxb_mem_load (param $mode i32) (param $addr i32) (param $width i32) (result i32)
    (if (i32.eq (local.get $mode) (i32.const 2)) (then unreachable))
    (if (result i32) (i32.eq (local.get $width) (i32.const 1))
      (then (i32.load8_u (local.get $addr)))
      (else (if (result i32) (i32.eq (local.get $width) (i32.const 2))
        (then (i32.load16_u (local.get $addr)))
        (else (if (result i32) (i32.eq (local.get $width) (i32.const 4))
          (then (i32.load (local.get $addr)))
          (else unreachable))))))
  )
  (func $uxb_mem_store (param $mode i32) (param $addr i32) (param $value i32) (param $width i32) (result i32)
    (if (i32.eq (local.get $mode) (i32.const 2)) (then unreachable))
    (if (i32.eq (local.get $width) (i32.const 1))
      (then (i32.store8 (local.get $addr) (local.get $value)))
      (else (if (i32.eq (local.get $width) (i32.const 2))
        (then (i32.store16 (local.get $addr) (local.get $value)))
        (else (if (i32.eq (local.get $width) (i32.const 4))
          (then (i32.store (local.get $addr) (local.get $value)))
          (else unreachable))))))
    i32.const 1
  )
  (func $uxb_mem_copy (param $mode i32) (param $src i32) (param $dst i32) (param $count i32) (param $width i32) (result i32)
    (if (i32.eq (local.get $mode) (i32.const 2)) (then unreachable))
    (memory.copy (local.get $dst) (local.get $src) (i32.mul (local.get $count) (local.get $width)))
    i32.const 1
  )
  (func $uxb_mem_fill (param $mode i32) (param $dst i32) (param $value i32) (param $count i32) (param $width i32) (result i32)
    (local $i i32)
    (if (i32.eq (local.get $mode) (i32.const 2)) (then unreachable))
    i32.const 0
    local.set $i
    block $done
      loop $fill
        (br_if $done (i32.ge_u (local.get $i) (local.get $count)))
        (if (i32.eq (local.get $width) (i32.const 1)) (then
          (i32.store8 (i32.add (local.get $dst) (local.get $i)) (local.get $value))
        ) (else (if (i32.eq (local.get $width) (i32.const 2)) (then
          (i32.store16 (i32.add (local.get $dst) (i32.mul (local.get $i) (i32.const 2))) (local.get $value))
        ) (else (if (i32.eq (local.get $width) (i32.const 4)) (then
          (i32.store (i32.add (local.get $dst) (i32.mul (local.get $i) (i32.const 4))) (local.get $value))
        ) (else unreachable))))))
        (local.set $i (i32.add (local.get $i) (i32.const 1)))
        br $fill
      end
    end
    i32.const 1
  )
  (func $uxb_mem_read_sequence (param $mode i32) (param $addr i32) (param $length i32) (result i32)
    (if (i32.eq (local.get $mode) (i32.const 2)) (then unreachable))
    (if (i32.gt_u (local.get $length) (i32.const 65535)) (then unreachable))
    (memory.copy (i32.const 1048576) (local.get $addr) (local.get $length))
    (i32.store8 (i32.add (i32.const 1048576) (local.get $length)) (i32.const 0))
    i32.const 1048576
  )
  (func $uxb_mem_write_sequence (param $mode i32) (param $dst i32) (param $src i32) (param $length i32) (result i32)
    (if (i32.eq (local.get $mode) (i32.const 2)) (then unreachable))
    (memory.copy (local.get $dst) (local.get $src) (local.get $length))
    i32.const 1
  )
  (func $MAIN (result i32)
    (local $__pc i32)
    (local $__result i32)
    (local $__T1 i32)
    (local $X i32)
    (local $__T2 i32)
    i32.const 0
    local.set $__pc
    block $exit
      loop $dispatch
        local.get $__pc
        i32.const 0
        i32.eq
        if
      ;; .\tests\coordination_20260913\s026_wat_only_probe.uxb:1:1 LOAD_CONST lexeme=DIM
      i32.const 0
      local.set $__T1
      ;; .\tests\coordination_20260913\s026_wat_only_probe.uxb:1:1 STORE_VAR lexeme=DIM
      local.get $__T1
      local.set $X
      ;; .\tests\coordination_20260913\s026_wat_only_probe.uxb:2:8 LOAD_CONST lexeme=+
      i32.const 42
      local.set $__T2
      ;; .\tests\coordination_20260913\s026_wat_only_probe.uxb:2:8 STORE_VAR lexeme=+
      local.get $__T2
      local.set $X
      i32.const 1
      local.get $X
      i32.const 0
      i32.const 0
      i32.const 0
      call $uxb_host_call4
      drop
      i32.const 1000
      i32.const 0
      i32.const 0
      i32.const 0
      i32.const 0
      call $uxb_host_call4
      drop
      ;; .\tests\coordination_20260913\s026_wat_only_probe.uxb:3:7 RET lexeme=x
      i32.const 0
      local.set $__result
      br $exit
          br $exit
        end
        br $exit
      end
    end
    local.get $__result
  )
  (export "MAIN" (func $MAIN))
)
