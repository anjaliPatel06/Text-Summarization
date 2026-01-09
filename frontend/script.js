async function summarizeText() {
    const inputText = document.getElementById("inputText").value.trim();
    const outputText = document.getElementById("outputText");
    const loader = document.getElementById("loader");

    if (!inputText) {
        outputText.innerText = "Please enter some text to summarize.";
        return;
    }

    loader.style.display = "block";
    outputText.innerText = "";

    try {
        const response = await fetch("/summarize", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: inputText })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();
        outputText.innerText = data.summary;

    } catch (error) {
        outputText.innerText = "Error while summarizing. Please try again.";
        console.error(error);

    } finally {
        loader.style.display = "none";
    }
}
