// BookNest Splash Screen Ticker & Auto-Transition (2.3s)
document.addEventListener('DOMContentLoaded', () => {
    const splashContainer = document.querySelector('.splash-container');
    const homeUrl = splashContainer ? splashContainer.dataset.homeUrl : '/home/';
    const progressBarFill = document.querySelector('.progress-bar-fill');
    const progressPercentText = document.getElementById('progress-percent');

    const totalDuration = 2300; // 2.3 seconds
    const intervalTime = 30;
    let elapsedTime = 0;
    let isTransitioning = false;

    const timer = setInterval(() => {
        elapsedTime += intervalTime;
        const percent = Math.min(100, Math.floor((elapsedTime / totalDuration) * 100));
        
        if (progressBarFill) {
            progressBarFill.style.width = percent + '%';
        }
        if (progressPercentText) {
            progressPercentText.innerText = percent;
        }

        if (elapsedTime >= totalDuration) {
            clearInterval(timer);
            triggerTransition();
        }
    }, intervalTime);

    // Instant skip on user click
    document.body.addEventListener('click', () => {
        clearInterval(timer);
        if (progressBarFill) progressBarFill.style.width = '100%';
        if (progressPercentText) progressPercentText.innerText = '100';
        triggerTransition();
    });

    function triggerTransition() {
        if (isTransitioning) return;
        isTransitioning = true;
        if (splashContainer) {
            splashContainer.classList.add('fade-out');
        }
        setTimeout(() => {
            window.location.href = homeUrl;
        }, 550);
    }
});
