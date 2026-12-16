const form = document.getElementById("session-form");
const table = document.getElementById("study-table");

async function loadEntries() {
    console.log("loading...");
    const response = await fetch("/entries");
    const entries = await response.json();

    while (table.rows.length > 1) table.deleteRow(1);

    entries.forEach((entry) => {
        const row = table.insertRow();
        row.insertCell().textContent = entry[1];
        row.insertCell().textContent = entry[2];
        row.insertCell().textContent = entry[3];
        row.insertCell().textContent = entry[4];
    });
}
form.addEventListener("submit", async (event) => {
    event.preventDefault();

    await fetch("/entries", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            subject: document.getElementById("subject-name").value,
            date: document.getElementById("date").value,
            duration: Number(document.getElementById("duration").value),
            note: document.getElementById("note").value,
        }),
    });

    loadEntries();
});

loadEntries();