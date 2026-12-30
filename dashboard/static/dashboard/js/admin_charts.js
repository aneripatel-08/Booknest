// Admin Dashboard Analytics Charts

function initAnalyticsCharts(bookTitles, bookOrders, catNames, catCounts) {
    // 1. Popular Books Bar Chart
    const booksCtx = document.getElementById('popularBooksChart');
    if (booksCtx && typeof Chart !== 'undefined') {
        new Chart(booksCtx, {
            type: 'bar',
            data: {
                labels: bookTitles,
                datasets: [{
                    label: 'Orders Count',
                    data: bookOrders,
                    backgroundColor: '#D97706',
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: { beginAtZero: true, ticks: { precision: 0 } }
                }
            }
        });
    }

    // 2. Category Distribution Doughnut Chart
    const catCtx = document.getElementById('categoryChart');
    if (catCtx && typeof Chart !== 'undefined') {
        new Chart(catCtx, {
            type: 'doughnut',
            data: {
                labels: catNames,
                datasets: [{
                    data: catCounts,
                    backgroundColor: [
                        '#D97706', '#6B4F3A', '#F4B942', '#3B82F6', '#10B981',
                        '#8B5CF6', '#EC4899', '#6366F1', '#14B8A6', '#F97316'
                    ]
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'bottom' }
                }
            }
        });
    }
}
