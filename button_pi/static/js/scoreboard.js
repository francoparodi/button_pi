// Keep the counters on the page in sync with the server over Socket.IO.
(function () {
  "use strict";

  const socket = io();

  socket.on("connect", () => console.info("Socket.IO connected"));

  // Payload: { "<pin>": <count>, ... }
  socket.on("counters", (counts) => {
    for (const [channel, count] of Object.entries(counts)) {
      const el = document.querySelector(`.count[data-channel="${channel}"]`);
      if (el) {
        el.textContent = count;
      }
    }
  });
})();
