function myFunction() {
    document.getElementById('my_button').innerHTML = 'Subscribed';
    alert('Subscribed Successfully');
}

function myFunction2() {
    document.getElementById('my_button2').innerHTML = '❤️';
    alert('Notification bell activated!');
}

function myFunction3() {
    document.getElementById('my_button3').innerHTML = 'Liked 👍';
    alert('Thanks for liking!');
}

// function click() {
//     // console.log('liked');
//     document.getElementById('my_button3').innerHTML = 'Liked';
//     alert('Thanks for liking!');
// }

function setupNavigation() {
    document.getElementById('contact-nav').ondblclick = function() {
        window.location.href = 'contactus.html';
    };
    document.getElementById('recipes-nav').ondblclick = function() {
        window.location.href = 'recipe.html';
    };
}

window.onload = setupNavigation;

function sayHello() {
    console.log("Welcome!");
}

// function toggleTheme() {
//     const body = document.body;
//     const themeToggle = document.getElementById('themeToggle');
//     const isDarkMode = body.classList.toggle('dark-mode');

//     if (isDarkMode) {
//         themeToggle.textContent = '🌙';
//     } else {
//         themeToggle.textContent = '🌞';
//     }
// }

const quotes = [
    "Cooking is love made visible.",
    "Good food is the foundation of genuine happiness.",
    "Happiness is homemade.",
    "Life is a combination of magic and pasta.",
    "The secret ingredient is always love."
];

let quoteIndex = 0;

function changeQuote() {
    const introElement = document.getElementById('intro');
    introElement.textContent = quotes[quoteIndex];
    quoteIndex = (quoteIndex + 1) % quotes.length;
}

// Change the quote every 5 seconds
setInterval(changeQuote, 5000);

// Function to toggle between light and dark mode
function toggleTheme() {
    const bodyElement = document.body;
    if (bodyElement.classList.contains('light-mode')) {
        bodyElement.classList.replace('light-mode', 'dark-mode');
    } else {
        bodyElement.classList.replace('dark-mode', 'light-mode');
    }
}


function toggleTheme() {
    const body = document.body;
    const themeToggle = document.getElementById('themeToggle');
    const isDarkMode = body.classList.toggle('dark-mode');

    if (isDarkMode) {
        themeToggle.textContent = '🌙';
    } else {
        themeToggle.textContent = '🌞';
    }
}
 document.addEventListener("DOMContentLoaded", function() {
        var typed = new Typed('.multiple-text', {
            strings: ['Dont Forget to','Like', 'Comment', 'Subscribe'],
            typeSpeed: 50,
            backSpeed: 50,
            backDelay: 1000,
            loop: true
        });
    });
