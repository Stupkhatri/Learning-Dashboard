const form = document.getElementById("session-form");
form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const studydata = {
        subject: document.getElementById("subject-name").value,
        date: document.getElementById("date").value,
        duration: document.getElementById("duration").value,
        note: document.getElementById("note").value,
    };

    const response = await fetch("/entries", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(studydata),
    });
    console.log("status:", response.status);
    console.log(await response.json());

const table = document.getElementById("study-table");

});