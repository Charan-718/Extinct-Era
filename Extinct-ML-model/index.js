document.getElementById("predict-btn").addEventListener("click", async () => {
    const yearsLived = document.getElementById("years-lived").value;
    const extinctionReason = document.getElementById("extinction-reason").value;
    const resultDiv = document.getElementById("result");

    if (!yearsLived || !extinctionReason) {
        resultDiv.innerText = "Please fill in all fields!";
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                years_lived: parseFloat(yearsLived),
                extinction_reason: extinctionReason,
            }),
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.statusText}`);
        }

        const data = await response.json();
        resultDiv.innerText = `Predicted Species: ${data.predicted_species}`;
    } catch (error) {
        console.error("Error predicting species:", error);
        resultDiv.innerText = "An error occurred while predicting the species. Please try again.";
    }
});
