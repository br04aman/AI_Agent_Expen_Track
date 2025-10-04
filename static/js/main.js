document.getElementById('expenseForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const category = document.getElementById('category').value;
    const amount = document.getElementById('amount').value;

    try {
        const response = await fetch('/api/expenses', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ category, amount }),
        });

        if (response.ok) {
            document.getElementById('category').value = '';
            document.getElementById('amount').value = '';
            showSummary('monthly'); // Refresh summary
        }
    } catch (error) {
        console.error('Error:', error);
    }
});

async function showSummary(period) {
    try {
        const response = await fetch(`/api/summary/${period}`);
        const data = await response.json();
        
        let html = `<h5>${period.charAt(0).toUpperCase() + period.slice(1)} Summary</h5>`;
        
        if (data.message) {
            html += `<p>${data.message}</p>`;
        } else {
            html += '<ul class="list-group">';
            for (const [key, amount] of Object.entries(data.summary)) {
                html += `<li class="list-group-item d-flex justify-content-between align-items-center">
                    ${key}
                    <span class="badge bg-primary rounded-pill">₹${amount.toFixed(2)}</span>
                </li>`;
            }
            html += `<li class="list-group-item d-flex justify-content-between align-items-center fw-bold">
                Total
                <span class="badge bg-success rounded-pill">₹${data.total.toFixed(2)}</span>
            </li>`;
            html += '</ul>';
        }
        
        document.getElementById('summaryContent').innerHTML = html;
    } catch (error) {
        console.error('Error:', error);
    }
}

// Show monthly summary by default
showSummary('monthly');