const form = document.getElementById("submission-form");
const success = document.getElementById("success");
const errormessage = document.getElementById("error")

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const formData = new FormData(form);

    try {
        const response = await fetch("/api/submissions", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Submission failed :(");
        }

        form.hidden = true;
        success.hidden = false;
        
    } catch (error) {
        errorMessage.hidden = false;
    }
});