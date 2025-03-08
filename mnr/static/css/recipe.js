function setupNavigation() {
    document.getElementById('rec').ondblclick = function() {
        window.location.href = 'mnr.html';
    };
}
window.onload = setupNavigation;

function toggleRecipe(recipeId) {
    const recipeElement = document.getElementById(recipeId);
    if (recipeElement.classList.contains('hidden')) {
        recipeElement.classList.remove('hidden');
    } else {
        recipeElement.classList.add('hidden');
    }
}


function toggleTheme() {
    const bodyElement = document.body;
    if (bodyElement.classList.contains('light-mode')) {
        bodyElement.classList.replace('light-mode', 'dark-mode');
    } else {
        bodyElement.classList.replace('dark-mode', 'light-mode');
    }
}

document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.card img');
    cards.forEach(card => {
        card.style.padding = '20px'; // Adjust the value to set the desired spacing
    });
});

