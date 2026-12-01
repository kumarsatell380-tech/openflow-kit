const agentSelect = document.getElementById("agent");
const output = document.getElementById("output");

fetch("/agents")
  .then((r) => r.json())
  .then((d) => {
    d.agents.forEach((name) => {
      const opt = document.createElement("option");
      opt.value = name;
      opt.textContent = name;
      agentSelect.appendChild(opt);
    });
  });

document.getElementById("run").addEventListener("click", async () => {
  output.textContent = "...";
  const res = await fetch("/run", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      agent: agentSelect.value,
      task: document.getElementById("task").value,
    }),
  });
  const data = await res.json();
  output.textContent =
    data.agent === "ai"
      ? data.result || data.error
      : JSON.stringify(data, null, 2);
});
