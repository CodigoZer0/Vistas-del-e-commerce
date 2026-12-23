$(document).ready(function () {
    // Renderiza un gráfico de Chart.js dentro del elemento <canvas> indicado
    function renderChart(canvasElement, labels, data, chartLabel, chartType) {
        const ctx = canvasElement.getContext("2d");

        new Chart(ctx, {
            type: chartType || "bar",
            data: {
                labels: labels,
                datasets: [
                    {
                        label: chartLabel,
                        data: data,
                        backgroundColor: "rgba(54, 162, 235, 0.35)",
                        borderColor: "rgba(54, 162, 235, 1)",
                        borderWidth: 2,
                    },
                ],
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                    },
                },
            },
        });
    }

    // Realiza la solicitud Ajax GET a la vista de Django y dibuja el gráfico
    function getSalesData(canvasElement) {
        const $canvas = $(canvasElement);
        const url = $canvas.data("url");
        const type = $canvas.data("type") || "week";
        const chartLabel = $canvas.data("label") || "Ventas ($)";
        const chartType = $canvas.data("chart-type") || "bar";

        $.ajax({
            url: url,
            method: "GET",
            data: { type: type },
            headers: {
                "X-Requested-With": "XMLHttpRequest",
            },
            success: function (responseData) {
                renderChart(
                    canvasElement,
                    responseData.labels || [],
                    responseData.data || [],
                    chartLabel,
                    chartType
                );
            },
            error: function (error) {
                console.error("Error al recuperar los datos de ventas:", error);
            },
        });
    }

    // Busca todos los <canvas class="render-chart"> y carga sus datos dinámicamente
    const chartsToRender = $(".render-chart");
    $.each(chartsToRender, function (index, canvasElement) {
        getSalesData(canvasElement);
    });
});
