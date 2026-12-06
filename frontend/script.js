
const button = document.getElementById("analyze-btn");

button.addEventListener("click", async () => {
    const destination = document.getElementById("destination").value;
    const month = document.getElementById("month").value;

    const result = document.getElementById("result");
    const resultContent = document.getElementById("resultContent");

    result.classList.remove("hidden");
    resultContent.innerHTML = "<p>Analysing historical weather...</p>";

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                destination: destination,
                month: Number(month)
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        resultContent.innerHTML = `
            <h3>${data.destination} - Month ${data.month}</h3>

            <h2>${data.weather_type}</h2>

            <p>Average Temperature: ${data.avg_temperature} °C</p>
            <p>Maximum Temperature: ${data.max_temperature} °C</p>
            <p>Minimum Temperature: ${data.min_temperature} °C</p>
            <p>Total Rainfall: ${data.total_rainfall} mm</p>
            <p>Rainy Days: ${data.rainy_days}</p>

            <p><b>Data:</b> Historical weather analysis (2015–2025)</p>
        `;

    } catch (error) {
        resultContent.innerHTML = `
            <p style="color:red;">Error: ${error.message}</p>
            <p>Check whether the Flask backend is running.</p>
        `;
    }
});
