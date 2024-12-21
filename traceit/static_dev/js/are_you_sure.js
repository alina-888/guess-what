let ignoreUnloadWarning = false;

document.querySelectorAll('.ignore-warning').forEach((button) => {
    button.addEventListener('click', () => {
        ignoreUnloadWarning = true;
    });
});


let isRedirecting = false;
function redirect(url) {
    isRedirecting = true;
    window.location.href = url;
}


window.addEventListener('keydown', (event) => {
    if (event.key === 'F5' || (event.ctrlKey && event.key === 'r')) {
        ignoreUnloadWarning = true;
    }
});

window.addEventListener('beforeunload', (event) => {
    if (ignoreUnloadWarning || isRedirecting) {
        ignoreUnloadWarning = false;
        isRedirecting = false;
        return;
    }
    event.preventDefault();
    event.returnValue = '';
});
