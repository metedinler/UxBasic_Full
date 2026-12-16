%%TARGET WEB
%%HTML_BEGIN "index.html" BODY
<canvas id="screen" width="800" height="600"></canvas>
%%HTML_END
%%JS_BEGIN "canvas.js" RUNTIME
const canvas = document.getElementById("screen");
if (canvas) {
  const context = canvas.getContext("2d");
  context.clearRect(0, 0, 800, 600);
  context.fillRect(10, 10, 120, 60);
  context.fillText("uXBasic Canvas", 20, 100);
}
%%JS_END
PRINT "CANVAS_READY"
