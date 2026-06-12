document.addEventListener("DOMContentLoaded", () => {
    const hiringCanvas = document.getElementById("hiringChart");
    if (hiringCanvas && window.Chart) {
        new Chart(hiringCanvas, {
            type: "bar",
            data: {
                labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
                datasets: [
                    {
                        label: "Applications",
                        data: [32, 45, 61, 74, 83, 96],
                        backgroundColor: "#0b3a75",
                    },
                    {
                        label: "Shortlisted",
                        data: [10, 16, 21, 28, 35, 42],
                        backgroundColor: "#1f8a70",
                    },
                ],
            },
            options: { responsive: true, plugins: { legend: { position: "bottom" } } },
        });
    }

    const funnelCanvas = document.getElementById("funnelChart");
    if (funnelCanvas && window.Chart) {
        new Chart(funnelCanvas, {
            type: "doughnut",
            data: {
                labels: ["Applied", "Under Review", "Shortlisted", "Rejected", "Interview"],
                datasets: [
                    {
                        data: [120, 76, 42, 28, 18],
                        backgroundColor: ["#0b3a75", "#407bbf", "#1f8a70", "#d9534f", "#f2b705"],
                    },
                ],
            },
            options: { responsive: true, plugins: { legend: { position: "bottom" } } },
        });
    }
});
