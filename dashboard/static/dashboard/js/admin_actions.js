// Admin Panel Actions & Interactivity

document.addEventListener('DOMContentLoaded', () => {
    // Confirm delete prompts
    const deleteBtns = document.querySelectorAll('.confirm-delete');
    deleteBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });
});
