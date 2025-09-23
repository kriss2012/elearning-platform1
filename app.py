from flask import Flask, render_template_string
import json
import webview

# 1. Initialize the Flask App (do this only once at the top)
app = Flask(__name__)


# 2. Define all your data and templates
# --- MASSIVELY EXPANDED E-LEARNING DATABASE ---
E_LEARNING_DATA = {
    "subjects": [
        {
            "id": "python", "title": "Python Programming", "icon": "🐍", "color": "bg-blue-500", "description": "From variables to advanced object-oriented programming.",
            "basic": [
                {"title": "Variables & Data Types", "content": "Variables are containers for storing data. Python has types like strings (text), integers (numbers), and booleans (True/False). A variable is created the moment you first assign a value to it.", "challenge": {"type": "fill-in-the-blank", "question": "To store the number 10 in a variable named 'age', you would write: `age = __`", "answer": "10"}, "xp": 100},
                {"title": "User Input", "content": "You can get input from the user using the `input()` function. This function prompts the user for input and returns what they typed as a string.", "challenge": {"type": "fill-in-the-blank", "question": "The function to get user input is `______()`.", "answer": "input"}, "xp": 100},
                {"title": "Conditional Statements", "content": "To control the flow of a program, you use `if`, `elif`, and `else` statements. They execute code only if a certain condition is true.", "challenge": {"type": "multiple-choice", "question": "Which keyword runs if the `if` condition is false?", "options": ["maybe", "then", "else", "when"], "answer": "else"}, "xp": 100},
                {"title": "Lists", "content": "A list is a collection which is ordered and changeable. In Python lists are written with square brackets. e.g., `my_list = [\"apple\", \"banana\"]`.", "challenge": {"type": "fill-in-the-blank", "question": "You can get the first item of a list called `fruits` with `fruits[__]`.", "answer": "0"}, "xp": 100},
                {"title": "For Loops", "content": "A `for` loop is used for iterating over a sequence (like a list, tuple, or string). It executes a set of statements, once for each item in the sequence.", "challenge": {"type": "fill-in-the-blank", "question": "To loop through a list called `colors`, you'd write: `___ color in colors:`", "answer": "for"}, "xp": 100},
                {"title": "While Loops", "content": "A `while` loop executes a set of statements as long as a condition is true. It's useful when you don't know beforehand how many times you need to loop.", "challenge": {"type": "multiple-choice", "question": "What kind of loop continues as long as a condition is true?", "options": ["For Loop", "If Loop", "While Loop", "Sequence Loop"], "answer": "While Loop"}, "xp": 100},
                {"title": "String Manipulation", "content": "Strings are sequences of characters. You can perform many operations on them, like slicing `[start:end]`, finding the length with `len()`, and changing case with `.upper()` or `.lower()`.", "challenge": {"type": "fill-in-the-blank", "question": "To get the length of a string `s`, you use `___(s)`.", "answer": "len"}, "xp": 100},
            ],
            "intermediate": [
                {"title": "Functions", "content": "A function is a block of reusable code that runs when called. You use the `def` keyword to define one. Functions can accept arguments and return values.", "challenge": {"type": "fill-in-the-blank", "question": "To define a function in Python, you use the keyword `___`.", "answer": "def"}, "xp": 150},
                {"title": "Dictionaries", "content": "Dictionaries store data in key:value pairs. They are unordered, changeable, and indexed. Written with curly brackets.", "challenge": {"type": "multiple-choice", "question": "How do you get the value 'Ford' from `car = {\"brand\": \"Ford\"}`?", "options": ["car(brand)", "car['brand']", "car.brand"], "answer": "car['brand']"}, "xp": 150},
                {"title": "Tuples and Sets", "content": "A Tuple is a collection which is ordered and unchangeable, written with round brackets. A Set is a collection which is unordered and unindexed, with no duplicate members, written with curly brackets.", "challenge": {"type": "multiple-choice", "question": "Which data structure does not allow duplicate items?", "options": ["List", "Tuple", "Dictionary", "Set"], "answer": "Set"}, "xp": 150},
                {"title": "List Comprehensions", "content": "A concise and elegant way to create lists. It consists of brackets containing an expression followed by a for clause.", "challenge": {"type": "fill-in-the-blank", "question": "Create a list of squares for 0-4: `squares = [x**2 ___ x in range(5)]`", "answer": "for"}, "xp": 150},
                {"title": "Error Handling", "content": "The `try...except` block lets you handle errors gracefully. The `try` block contains code that might cause an error. The `except` block contains the code that executes if an error occurs.", "challenge": {"type": "fill-in-the-blank", "question": "To handle a potential error, you place the risky code inside a `____` block.", "answer": "try"}, "xp": 150},
                {"title": "Modules & Packages", "content": "A module is a file containing Python code. A package is a folder of modules. You use the `import` statement to use code from a module.", "challenge": {"type": "fill-in-the-blank", "question": "To use the `math` module in your code, you would type `______ math`.", "answer": "import"}, "xp": 150},
                {"title": "File Handling", "content": "Python has functions for creating, reading, updating, and deleting files. Use `open()` to get a file object. 'r' is for read, 'w' for write.", "challenge": {"type": "multiple-choice", "question": "Which mode is for reading a file?", "options": ["'r'", "'w'", "'a'", "'x'"], "answer": "'r'"}, "xp": 150},
            ],
            "advanced": [
                {"title": "Classes & Objects (OOP)", "content": "Python is an object-oriented language. A Class is like a blueprint for creating objects. Objects are instances of a class.", "challenge": {"type": "multiple-choice", "question": "Which method is the constructor for a class?", "options": ["__main__", "__init__", "__create__", "__object__"], "answer": "__init__"}, "xp": 200},
                {"title": "Inheritance", "content": "Inheritance allows us to define a class that inherits all the methods and properties from another class. The parent class is the class being inherited from, also called base class.", "challenge": {"type": "multiple-choice", "question": "What concept allows a class to get properties from another class?", "options": ["Polymorphism", "Encapsulation", "Inheritance", "Abstraction"], "answer": "Inheritance"}, "xp": 200},
                {"title": "Decorators", "content": "Decorators allow you to add new functionality to an existing function without modifying its structure. You use the `@` symbol.", "challenge": {"type": "fill-in-the-blank", "question": "To apply a decorator to a function, you use the `_` symbol before it.", "answer": "@"}, "xp": 200},
                {"title": "Generators", "content": "Generators are a simple way to create iterators. They are written like regular functions but use the `yield` statement whenever they want to return data.", "challenge": {"type": "fill-in-the-blank", "question": "Instead of `return`, a generator function uses the `_____` keyword.", "answer": "yield"}, "xp": 200},
                {"title": "API Requests", "content": "You can use the `requests` library to send HTTP requests to APIs. `requests.get(url)` is used to fetch data from a web service.", "challenge": {"type": "multiple-choice", "question": "Which `requests` method is used to fetch data from a URL?", "options": ["post()", "delete()", "get()", "fetch()"], "answer": "get()"}, "xp": 200},
                {"title": "Virtual Environments", "content": "A virtual environment is a self-contained directory that contains a specific version of Python and its packages. This isolates your project dependencies from other projects. The command is `python -m venv myenv`.", "challenge": {"type": "fill-in-the-blank", "question": "A common tool for creating isolated Python environments is `____`.", "answer": "venv"}, "xp": 200},
            ]
        },
        {
            "id": "html_js", "title": "HTML & JavaScript", "icon": "⚙️", "color": "bg-yellow-500", "description": "Build and control interactive web pages.",
            "basic": [
                 {"title": "HTML Tags", "content": "HTML uses 'tags' to structure content. `<h1>` is a heading, `<p>` is a paragraph, `<a>` is a link.", "challenge": {"type": "fill-in-the-blank", "question": "Which tag is used to create a hyperlink (a link)?", "answer": "<a>"}, "xp": 100},
                 {"title": "HTML Document Structure", "content": "A standard HTML document includes `<!DOCTYPE html>`, `<html>`, `<head>`, and `<body>` tags. The `<head>` contains meta-information, and the `<body>` contains the visible page content.", "challenge": {"type": "multiple-choice", "question": "Which tag contains the visible content of a webpage?", "options": ["<head>", "<body>", "<html>", "<title>"], "answer": "<body>"}, "xp": 100},
                 {"title": "CSS Selectors", "content": "CSS selectors 'find' HTML elements to style. You can select by tag, class (`.classname`), or id (`#idname`).", "challenge": {"type": "multiple-choice", "question": "Which selector targets an element with `id=\"header\"`?", "options": [".header", "#header", "header", "*header"], "answer": "#header"}, "xp": 100},
                 {"title": "The Box Model", "content": "In CSS, every HTML element is treated as a box with four parts: content, padding, border, and margin. Understanding this is key to layout.", "challenge": {"type": "fill-in-the-blank", "question": "The space between the content and the border is called `_______`.", "answer": "padding"}, "xp": 100},
                 {"title": "JavaScript Variables", "content": "You can declare variables using `var`, `let`, or `const`. `let` is block-scoped, and `const` is for values that won't be reassigned.", "challenge": {"type": "fill-in-the-blank", "question": "To declare a variable that cannot be changed, use `______`.", "answer": "const"}, "xp": 100},
                 {"title": "JS Data Types", "content": "JavaScript has several data types including String, Number, Boolean, Object, and Undefined. Use `typeof` to see the type of a variable.", "challenge": {"type": "multiple-choice", "question": "What is the type of `true`?", "options": ["String", "Number", "Boolean", "Object"], "answer": "Boolean"}, "xp": 100},
                 {"title": "JS Functions", "content": "A JavaScript function is a block of code designed to perform a particular task. A function is executed when 'something' invokes it (calls it).", "challenge": {"type": "fill-in-the-blank", "question": "You define a JavaScript function with the `________` keyword.", "answer": "function"}, "xp": 100},
            ],
            "intermediate": [
                 {"title": "DOM Manipulation", "content": "The DOM represents the page so programs can change it. `document.getElementById()` selects an element.", "challenge": {"type": "multiple-choice", "question": "Which JS method finds an HTML element by its id?", "options": ["getElementByName", "querySelector", "getElementById"], "answer": "getElementById"}, "xp": 150},
                 {"title": "Event Listeners", "content": "To make a page interactive, you listen for events like clicks. `element.addEventListener('click', function)` runs code when the element is clicked.", "challenge": {"type": "fill-in-the-blank", "question": "The event name for a mouse click is `\'_____\'`.", "answer": "click"}, "xp": 150},
                 {"title": "CSS Flexbox", "content": "Flexbox is a one-dimensional layout model for arranging items in rows or columns. It makes it easy to align items.", "challenge": {"type": "multiple-choice", "question": "To make a container a flex container, you set its display property to:", "options": ["block", "inline", "grid", "flex"], "answer": "flex"}, "xp": 150},
                 {"title": "JS Arrays", "content": "An array is a special variable, which can hold more than one value at a time. Methods like `.push()`, `.pop()`, and `.map()` are common.", "challenge": {"type": "fill-in-the-blank", "question": "To add an item to the end of an array `arr`, you use `arr.____()`.", "answer": "push"}, "xp": 150},
                 {"title": "JS Objects", "content": "Objects are variables too. But objects can contain many values. The values are written as name:value pairs (name and value separated by a colon).", "challenge": {"type": "multiple-choice", "question": "How do you access the `name` property of an object `person`?", "options": ["person->name", "person('name')", "person.name", "person.get('name')"], "answer": "person.name"}, "xp": 150},
                 {"title": "Fetch API", "content": "The Fetch API provides an interface for fetching resources (including across the network). It returns a Promise, which represents the eventual completion of the request.", "challenge": {"type": "fill-in-the-blank", "question": "The modern way to make network requests in JavaScript is using `_____()`.", "answer": "fetch"}, "xp": 150},
                 {"title": "Promises", "content": "A Promise is an object representing the eventual completion or failure of an asynchronous operation. It can be in one of three states: pending, fulfilled, or rejected.", "challenge": {"type": "fill-in-the-blank", "question": "After a promise is fulfilled, you can process the result using the `.____()` method.", "answer": "then"}, "xp": 150},
            ],
             "advanced": [
                {"title": "Async/Await", "content": "`async` and `await` are syntax to work with promises more comfortably. `async` makes a function return a Promise. `await` makes a function wait for a Promise.", "challenge": {"type": "fill-in-the-blank", "question": "To pause a function until a Promise settles, you use `______`.", "answer": "await"}, "xp": 200},
                {"title": "Local Storage", "content": "Web storage API that allows you to store key/value pairs locally in the browser. Data persists even after the browser is closed.", "challenge": {"type": "multiple-choice", "question": "How do you save an item to Local Storage?", "options": ["localStorage.save()", "localStorage.add()", "localStorage.setItem()", "localStorage.write()"], "answer": "localStorage.setItem()"}, "xp": 200},
                {"title": "ES6 Modules", "content": "Modules allow you to split your code into separate files. Use `export` to expose functions/variables and `import` to use them.", "challenge": {"type": "fill-in-the-blank", "question": "To make a function available in another file, you use `______`.", "answer": "export"}, "xp": 200},
                {"title": "CSS Grid", "content": "CSS Grid Layout is a two-dimensional grid-based layout system. It's excellent for creating complex layouts that were historically difficult to achieve with CSS.", "challenge": {"type": "multiple-choice", "question": "To make a container a grid container, you set its display property to:", "options": ["block", "flex", "grid", "layout"], "answer": "grid"}, "xp": 200},
                {"title": "Web Accessibility (A11y)", "content": "Web accessibility means that websites, tools, and technologies are designed so that people with disabilities can use them. Using semantic HTML (like `<nav>`, `<main>`) is a core principle.", "challenge": {"type": "fill-in-the-blank", "question": "The `___` attribute on an `<img>` tag is crucial for screen readers.", "answer": "alt"}, "xp": 200},
                {"title": "REST APIs", "content": "A REST API is an architectural style for providing standards between computer systems on the web, making it easier for systems to communicate with each other. Common methods are GET, POST, PUT, DELETE.", "challenge": {"type": "multiple-choice", "question": "Which HTTP method is typically used to retrieve data from a server?", "options": ["POST", "GET", "DELETE", "PUT"], "answer": "GET"}, "xp": 200},
            ]
        },
        {
            "id": "science", "title": "Science Concepts", "icon": "🔬", "color": "bg-green-500", "description": "From the water cycle to the laws of thermodynamics.",
             "basic": [
                 {"title": "The Water Cycle", "content": "The water cycle is the continuous movement of water on Earth. Key stages are evaporation (liquid to gas), condensation (gas to liquid), and precipitation (rain, snow).", "challenge": {"type": "multiple-choice", "question": "What is the process of water turning into vapor?", "options": ["Condensation", "Precipitation", "Evaporation"], "answer": "Evaporation"}, "xp": 100},
                 {"title": "Atoms", "content": "An atom is the smallest unit of matter. It consists of a nucleus (protons and neutrons) and electrons orbiting the nucleus.", "challenge": {"type": "fill-in-the-blank", "question": "The positively charged particle in an atom's nucleus is the `______`.", "answer": "proton"}, "xp": 100},
                 {"title": "States of Matter", "content": "The three main states of matter are solid, liquid, and gas. A solid has a definite shape and volume. A liquid has a definite volume but takes the shape of its container. A gas has no definite shape or volume.", "challenge": {"type": "multiple-choice", "question": "Which state of matter has a definite shape?", "options": ["Liquid", "Gas", "Solid", "Plasma"], "answer": "Solid"}, "xp": 100},
                 {"title": "The Solar System", "content": "Our solar system consists of the Sun and everything that orbits it, including eight planets. The order is Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.", "challenge": {"type": "fill-in-the-blank", "question": "The third planet from the Sun is `____`.", "answer": "Earth"}, "xp": 100},
                 {"title": "Food Chains", "content": "A food chain shows how energy is transferred from one living organism to another. It starts with a producer (like a plant) and ends with a consumer.", "challenge": {"type": "multiple-choice", "question": "Which of these is a producer in a food chain?", "options": ["Lion", "Grass", "Rabbit", "Human"], "answer": "Grass"}, "xp": 100},
                 {"title": "Gravity", "content": "Gravity is the force by which a planet or other body draws objects toward its center. The force of gravity keeps all of the planets in orbit around the sun.", "challenge": {"type": "fill-in-the-blank", "question": "The force that keeps you on the ground is called `______`.", "answer": "gravity"}, "xp": 100},
            ],
             "intermediate": [
                {"title": "Photosynthesis", "content": "Photosynthesis is the process used by plants to convert light energy into chemical energy. The key ingredients are water, carbon dioxide, and sunlight.", "challenge": {"type": "fill-in-the-blank", "question": "The green pigment in plants that absorbs light is `_________`.", "answer": "chlorophyll"}, "xp": 150},
                {"title": "Plate Tectonics", "content": "The Earth's outer shell is divided into several plates that glide over the mantle. The movement of these plates causes earthquakes and volcanoes.", "challenge": {"type": "multiple-choice", "question": "What is the name for the supercontinent that existed millions of years ago?", "options": ["Gondwana", "Laurasia", "Pangaea"], "answer": "Pangaea"}, "xp": 150},
                {"title": "Cell Theory", "content": "Cell theory states that all living things are composed of one or more cells, the cell is the basic unit of life, and new cells arise from existing cells.", "challenge": {"type": "multiple-choice", "question": "What is considered the basic unit of life?", "options": ["The Atom", "The Molecule", "The Cell", "The Organ"], "answer": "The Cell"}, "xp": 150},
                {"title": "DNA", "content": "Deoxyribonucleic acid (DNA) is a molecule that carries the genetic instructions for the development, functioning, growth and reproduction of all known organisms and many viruses.", "challenge": {"type": "fill-in-the-blank", "question": "DNA is famous for its double `_____` structure.", "answer": "helix"}, "xp": 150},
                {"title": "Chemical Reactions", "content": "A chemical reaction is a process that leads to the chemical transformation of one set of chemical substances to another. For example, rust is a reaction between iron and oxygen.", "challenge": {"type": "multiple-choice", "question": "What does H2O represent?", "options": ["Salt", "Sugar", "Water", "Oxygen"], "answer": "Water"}, "xp": 150},
                {"title": "Newton's Laws of Motion", "content": "Newton's three laws of motion are fundamental principles of classical mechanics. The first is inertia, the second is F=ma, and the third is action-reaction.", "challenge": {"type": "fill-in-the-blank", "question": "The law stating that for every action there is an equal and opposite reaction is Newton's `_____` Law.", "answer": "Third"}, "xp": 150},
            ],
             "advanced": [
                {"title": "General Relativity", "content": "Einstein's theory that gravity is a curvature of spacetime caused by mass and energy. Massive objects warp the spacetime around them.", "challenge": {"type": "fill-in-the-blank", "question": "According to Einstein, gravity is a curvature of `________`.", "answer": "spacetime"}, "xp": 200},
                {"title": "Thermodynamics", "content": "The laws of thermodynamics define physical quantities (temperature, energy, and entropy) that characterize thermodynamic systems at equilibrium. The second law states that the entropy of an isolated system always increases.", "challenge": {"type": "fill-in-the-blank", "question": "The measure of disorder or randomness in a system is called `_______`.", "answer": "entropy"}, "xp": 200},
                {"title": "Evolution by Natural Selection", "content": "The process whereby organisms better adapted to their environment tend to survive and produce more offspring. This theory was famously described by Charles Darwin.", "challenge": {"type": "multiple-choice", "question": "Who is most famous for the theory of evolution by natural selection?", "options": ["Gregor Mendel", "Albert Einstein", "Isaac Newton", "Charles Darwin"], "answer": "Charles Darwin"}, "xp": 200},
                {"title": "Quantum Mechanics", "content": "The branch of physics dealing with the behavior of matter and light on the atomic and subatomic scale. It introduces concepts like wave-particle duality and the uncertainty principle.", "challenge": {"type": "fill-in-the-blank", "question": "Heisenberg's `___________` Principle states you cannot know both the position and momentum of a particle at the same time.", "answer": "Uncertainty"}, "xp": 200},
                {"title": "Black Holes", "content": "A black hole is a region of spacetime where gravity is so strong that nothing—no particles or even electromagnetic radiation such as light—can escape from it. The boundary is called the event horizon.", "challenge": {"type": "fill-in-the-blank", "question": "The point of no return around a black hole is the event `_______`.", "answer": "horizon"}, "xp": 200},
                {"title": "Genetic Engineering", "content": "Genetic engineering is the direct manipulation of an organism's genes using biotechnology. It is used to change the genetic makeup of cells, including the transfer of genes within and across species boundaries.", "challenge": {"type": "multiple-choice", "question": "A famous tool for gene editing is known as:", "options": ["PCR", "CRISPR", "X-Ray", "MRI"], "answer": "CRISPR"}, "xp": 200},
            ]
        },
         {
            "id": "english", "title": "English Grammar", "icon": "📚", "color": "bg-red-500", "description": "Understand the rules that structure the English language.",
             "basic": [
                 {"title": "Nouns and Verbs", "content": "A noun is a naming word (person, place, thing). A verb is an action or state of being word.", "challenge": {"type": "multiple-choice", "question": "In 'The dog barks loudly,' what is the verb?", "options": ["dog", "The", "loudly", "barks"], "answer": "barks"}, "xp": 100},
                 {"title": "Adjectives", "content": "An adjective is a word that describes a noun. For example, in 'the big dog', 'big' is an adjective.", "challenge": {"type": "fill-in-the-blank", "question": "In 'a beautiful sunset', `________` is the adjective.", "answer": "beautiful"}, "xp": 100},
                 {"title": "Pronouns", "content": "A pronoun is a word that is used instead of a noun or noun phrase. Pronouns refer to either a noun that has already been mentioned or to a noun that does not need to be named specifically (he, she, it, they).", "challenge": {"type": "multiple-choice", "question": "In 'John is tired, so he went to sleep,' what is the pronoun?", "options": ["John", "is", "so", "he"], "answer": "he"}, "xp": 100},
                 {"title": "Punctuation", "content": "Punctuation marks are symbols that organize sentences. A period (.) ends a sentence. A comma (,) separates items in a list.", "challenge": {"type": "fill-in-the-blank", "question": "Which punctuation mark is used to end a question?", "answer": "?"}, "xp": 100},
                 {"title": "Sentence Types", "content": "There are four main types of sentences. Declarative (makes a statement), Interrogative (asks a question), Imperative (gives a command), and Exclamatory (shows strong feeling).", "challenge": {"type": "multiple-choice", "question": "Which type of sentence asks a question?", "options": ["Declarative", "Interrogative", "Imperative", "Exclamatory"], "answer": "Interrogative"}, "xp": 100},
            ],
             "intermediate": [
                 {"title": "Clauses", "content": "A clause is a group of words with a subject and a verb. An independent clause is a complete sentence. A subordinate clause is not.", "challenge": {"type": "multiple-choice", "question": "In 'She left because she was tired,' which is the subordinate clause?", "options": ["She left", "because she was tired"], "answer": "because she was tired"}, "xp": 150},
                 {"title": "Active vs Passive Voice", "content": "In active voice, the subject performs the action ('The cat chased the mouse'). In passive voice, the subject receives the action ('The mouse was chased by the cat').", "challenge": {"type": "multiple-choice", "question": "Which sentence is in the active voice?", "options": ["The ball was thrown by the boy.", "The boy threw the ball."], "answer": "The boy threw the ball."}, "xp": 150},
                 {"title": "Conjunctions", "content": "Conjunctions are words used to connect clauses or sentences. Coordinating conjunctions include 'for, and, nor, but, or, yet, so' (FANBOYS).", "challenge": {"type": "fill-in-the-blank", "question": "A common acronym for coordinating conjunctions is `_______`.", "answer": "FANBOYS"}, "xp": 150},
                 {"title": "Prepositions", "content": "A preposition is a word used to link nouns, pronouns, or phrases to other words within a sentence. They act to connect the people, objects, time and locations of a sentence (in, at, on, of, to).", "challenge": {"type": "multiple-choice", "question": "Which is a preposition in 'The cat is on the mat.'?", "options": ["cat", "is", "on", "mat"], "answer": "on"}, "xp": 150},
                 {"title": "Punctuation: Semicolon", "content": "A semicolon (;) is used to connect two closely related independent clauses. It suggests a closer relationship between the clauses than a period would.", "challenge": {"type": "fill-in-the-blank", "question": "The punctuation mark that connects two related sentences is the `________`.", "answer": "semicolon"}, "xp": 150},
            ],
            "advanced": [
                {"title": "Literary Devices", "content": "Techniques writers use for special effect. A simile compares using 'like' or 'as'. A metaphor is a direct comparison.", "challenge": {"type": "fill-in-the-blank", "question": "'The world is a stage' is an example of a ________.", "answer": "metaphor"}, "xp": 200},
                {"title": "Rhetorical Questions", "content": "A question asked for effect or to make a point, rather than to get an answer. e.g., 'Is the sky blue?'", "challenge": {"type": "multiple-choice", "question": "Which of these is a rhetorical question?", "options": ["What is your name?", "Can't we all just get along?"], "answer": "Can't we all just get along?"}, "xp": 200},
                {"title": "Logical Fallacies", "content": "A logical fallacy is an error in reasoning that renders an argument invalid. A common one is the 'ad hominem' fallacy, where you attack the person instead of their argument.", "challenge": {"type": "multiple-choice", "question": "Attacking a person instead of their argument is what kind of fallacy?", "options": ["Straw Man", "Ad Hominem", "Slippery Slope", "False Cause"], "answer": "Ad Hominem"}, "xp": 200},
                {"title": "Ethos, Pathos, Logos", "content": "These are the three modes of persuasion. Ethos is an appeal to authority/credibility, Pathos is an appeal to emotion, and Logos is an appeal to logic.", "challenge": {"type": "fill-in-the-blank", "question": "An appeal to the audience's emotions is called `______`.", "answer": "pathos"}, "xp": 200},
                {"title": "Parallelism", "content": "Parallelism is a balance within one or more sentences of similar phrases or clauses that have the same grammatical structure. For example, 'She likes cooking, jogging, and reading.'", "challenge": {"type": "multiple-choice", "question": "Which sentence uses parallelism correctly?", "options": ["She likes to cook, jog, and reading.", "She likes cooking, jogging, and reading."], "answer": "She likes cooking, jogging, and reading."}, "xp": 200},
            ]
        }
    ]
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Echo Gears - Gamified Learning Platform</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Poppins', sans-serif; }
        .card { transition: transform 0.3s ease, box-shadow 0.3s ease; }
        .card:hover { transform: translateY(-10px); box-shadow: 0 20px 25px -5px rgba(0,0,0,0.2); }
        .card h3 { word-break: break-word; } /* This is the fix for the long title issue */
        .fade-in { animation: fadeIn 0.5s ease-in-out; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
        .xp-bar-fill { transition: width 0.5s ease-in-out; }
        .toast-enter { animation: toast-in 0.5s forwards; }
        @keyframes toast-in { from { transform: translateY(-100%); } to { transform: translateY(0); } }
        .toast-exit { animation: toast-out 0.5s forwards; }
        @keyframes toast-out { from { transform: translateY(0); } to { transform: translateY(-100%); } }
        .xp-gain { animation: xp-popup 1s ease-out forwards; position: absolute; }
        @keyframes xp-popup { from { opacity: 1; transform: translateY(0); } to { opacity: 0; transform: translateY(-50px); } }
        .level-node { transition: all 0.3s ease; }
    </style>
</head>
<body class="bg-gray-900 text-white overflow-x-hidden">
    <div id="toast-container" class="fixed top-5 right-5 z-50"></div>
    <div id="app" class="min-h-screen p-4 sm:p-8">

        <div id="main-menu" class="text-center max-w-4xl mx-auto">
            <h1 class="text-5xl md:text-6xl font-bold mb-2">Welcome to <span class="text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-600">Echo Gears</span></h1>
            <p class="text-gray-400 text-lg mb-12">Choose a subject to start your learning adventure!</p>
            <div id="subject-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8"></div>
        </div>

        <div id="difficulty-selection" class="hidden text-center max-w-2xl mx-auto fade-in">
             <button id="back-to-menu-from-diff" class="mb-6 text-sm text-gray-400 hover:text-white transition">&larr; Back to Subjects</button>
            <h2 class="text-4xl font-bold mb-8">Select Difficulty</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6" id="difficulty-grid"></div>
        </div>
        
        <div id="learning-view" class="hidden max-w-4xl mx-auto">
            <div id="hud" class="fixed top-0 left-0 right-0 bg-gray-900/80 backdrop-blur-sm border-b border-gray-700 p-4 z-40">
                <div class="max-w-4xl mx-auto flex justify-between items-center">
                    <button id="back-to-difficulty" class="text-sm text-gray-400 hover:text-white transition">&larr; Back to Difficulty</button>
                    <div class="flex items-center gap-6">
                        <div id="hud-level" class="text-center">
                            <div class="font-bold text-lg text-yellow-400">LVL</div>
                            <div class="font-bold text-2xl">1</div>
                        </div>
                        <div class="flex-grow w-40">
                            <div class="flex justify-between text-xs mb-1"><span>XP</span><span id="hud-xp-text">0/100</span></div>
                            <div class="w-full bg-gray-700 rounded-full h-2.5"><div id="hud-xp-bar" class="bg-yellow-400 h-2.5 rounded-full xp-bar-fill" style="width: 0%"></div></div>
                        </div>
                        <div class="text-center">
                            <div class="font-bold text-lg text-green-400">SCORE</div>
                            <div id="hud-score" class="font-bold text-2xl">0</div>
                        </div>
                    </div>
                </div>
            </div>

            <div id="chapter-map-view" class="pt-24 text-center fade-in">
                <h2 id="map-title" class="text-3xl font-bold mb-8"></h2>
                <div id="chapter-nodes" class="flex flex-wrap justify-center gap-8"></div>
            </div>

            <div id="chapter-view" class="hidden pt-24 fade-in">
                <div id="content-area" class="bg-gray-800 p-8 rounded-2xl border border-gray-700 shadow-lg relative">
                    <div id="xp-popup-container" class="absolute top-4 right-4 text-lg font-bold text-yellow-400"></div>
                    <h3 id="level-title" class="text-2xl font-bold mb-4 text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-pink-600"></h3>
                    <p id="level-content" class="text-gray-300 leading-relaxed mb-8"></p>
                    <div id="challenge-area">
                        <p id="challenge-question" class="font-semibold text-lg mb-4"></p>
                        <div id="challenge-input-area"></div>
                    </div>
                    <div id="feedback-area" class="mt-4 p-4 rounded-lg text-center font-semibold hidden"></div>
                </div>
                <div class="text-center mt-8">
                    <button id="action-button" class="bg-purple-600 hover:bg-purple-700 text-white font-bold py-3 px-8 rounded-full text-lg transition duration-300 shadow-lg">Check Answer</button>
                </div>
            </div>
        </div>
    </div>

<script>
    const data = {{ data|tojson|safe }};

    const UI = {
        mainMenu: document.getElementById('main-menu'),
        difficultySelection: document.getElementById('difficulty-selection'),
        learningView: document.getElementById('learning-view'),
        subjectGrid: document.getElementById('subject-grid'),
        difficultyGrid: document.getElementById('difficulty-grid'),
        chapterMapView: document.getElementById('chapter-map-view'),
        chapterView: document.getElementById('chapter-view'),
        backToMenuBtn: document.getElementById('back-to-menu-from-diff'),
        backToDifficultyBtn: document.getElementById('back-to-difficulty'),
        hud: {
            level: document.querySelector('#hud-level div:last-child'),
            xpText: document.getElementById('hud-xp-text'),
            xpBar: document.getElementById('hud-xp-bar'),
            score: document.getElementById('hud-score'),
        }
    };

    let playerState = {
        level: 1,
        xp: 0,
        score: 0,
        achievements: [],
        subjectProgress: {} // { 'python-basic': [0, 1] }
    };
    
    let current = {
        subject: null,
        difficulty: null,
        chapters: [],
        chapterIndex: -1
    };

    const achievementsList = [
        { id: 'python_novice', name: 'Python Novice', description: 'Complete all basic Python chapters.', condition: () => checkProgress('python', 'basic') },
        { id: 'web_starter', name: 'Web Starter', description: 'Complete all basic HTML/JS chapters.', condition: () => checkProgress('html_js', 'basic') },
        { id: 'python_adept', name: 'Python Adept', description: 'Complete all intermediate Python chapters.', condition: () => checkProgress('python', 'intermediate') },
    ];

    function xpForNextLevel(level) { return 300 + (level - 1) * 150; }

    function updateHUD() {
        const nextLevelXP = xpForNextLevel(playerState.level);
        UI.hud.level.innerText = playerState.level;
        UI.hud.xpText.innerText = `${playerState.xp}/${nextLevelXP}`;
        UI.hud.xpBar.style.width = `${(playerState.xp / nextLevelXP) * 100}%`;
        UI.hud.score.innerText = playerState.score;
    }

    function addXP(amount) {
        playerState.xp += amount;
        playerState.score += amount;
        
        const xpContainer = document.getElementById('xp-popup-container');
        const xpPopup = document.createElement('div');
        xpPopup.className = 'xp-gain';
        xpPopup.innerText = `+${amount} XP`;
        xpContainer.appendChild(xpPopup);
        setTimeout(() => xpPopup.remove(), 1000);

        while (playerState.xp >= xpForNextLevel(playerState.level)) {
            playerState.xp -= xpForNextLevel(playerState.level);
            playerState.level++;
            showToast('Level Up!', `You've reached Level ${playerState.level}!`);
        }
        updateHUD();
        checkAchievements();
    }
    
    function checkProgress(subjectId, difficulty) {
        const subject = data.subjects.find(s => s.id === subjectId);
        if (!subject || !subject[difficulty]) return false;
        const chaptersForDifficulty = subject[difficulty];
        const progressKey = `${subjectId}-${difficulty}`;
        const completedChapters = playerState.subjectProgress[progressKey] || [];
        return completedChapters.length === chaptersForDifficulty.length;
    }

    function checkAchievements() {
        achievementsList.forEach(ach => {
            if (!playerState.achievements.includes(ach.id) && ach.condition()) {
                playerState.achievements.push(ach.id);
                showToast('Achievement Unlocked!', `${ach.name}: ${ach.description}`);
            }
        });
    }
    
    function showToast(title, message) {
        const toast = document.createElement('div');
        toast.className = 'toast-enter bg-gray-800 border-2 border-yellow-400 p-4 rounded-lg shadow-lg mb-4';
        toast.innerHTML = `<h4 class="font-bold text-yellow-400">🏆 ${title}</h4><p class="text-white">${message}</p>`;
        document.getElementById('toast-container').appendChild(toast);
        setTimeout(() => {
            toast.classList.remove('toast-enter');
            toast.classList.add('toast-exit');
            setTimeout(() => toast.remove(), 500);
        }, 5000);
    }

    function switchView(view) {
        ['mainMenu', 'difficultySelection', 'learningView'].forEach(v => UI[v].style.display = 'none');
        view.style.display = 'block';
    }

    function renderMainMenu() {
        UI.subjectGrid.innerHTML = '';
        data.subjects.forEach(subject => {
            const card = document.createElement('div');
            card.className = `card ${subject.color} p-8 rounded-2xl text-left cursor-pointer flex flex-col`;
            card.innerHTML = `
                <div class="text-5xl mb-4">${subject.icon}</div>
                <h3 class="text-2xl font-bold mb-2 flex-grow">${subject.title}</h3>
                <p class="text-gray-200">${subject.description}</p>
            `;
            card.onclick = () => renderDifficultySelection(subject.id);
            UI.subjectGrid.appendChild(card);
        });
        switchView(UI.mainMenu);
    }
    
    function renderDifficultySelection(subjectId) {
        current.subject = data.subjects.find(s => s.id === subjectId);
        UI.difficultyGrid.innerHTML = '';
        ['basic', 'intermediate', 'advanced'].forEach(diff => {
            if (current.subject[diff] && current.subject[diff].length > 0) {
                 const card = document.createElement('div');
                 card.className = 'card bg-gray-800 p-6 rounded-lg cursor-pointer';
                 card.innerHTML = `<h3 class="text-xl font-bold capitalize">${diff}</h3>`;
                 card.onclick = () => startDifficulty(diff);
                 UI.difficultyGrid.appendChild(card);
            }
        });
        switchView(UI.difficultySelection);
    }
    
    function startDifficulty(difficulty) {
        current.difficulty = difficulty;
        current.chapters = current.subject[difficulty];
        renderChapterMap();
        switchView(UI.learningView);
    }

    function renderChapterMap() {
        UI.chapterView.style.display = 'none';
        UI.chapterMapView.style.display = 'block';
        document.getElementById('map-title').innerText = `${current.subject.title} - ${current.difficulty.charAt(0).toUpperCase() + current.difficulty.slice(1)}`;
        const nodesContainer = document.getElementById('chapter-nodes');
        nodesContainer.innerHTML = '';
        const progressKey = `${current.subject.id}-${current.difficulty}`;
        const completed = playerState.subjectProgress[progressKey] || [];
        
        current.chapters.forEach((chapter, index) => {
            const node = document.createElement('div');
            let status = 'locked';
            if (completed.includes(index)) {
                status = 'completed';
            } else if (index === 0 || completed.includes(index - 1)) {
                status = 'unlocked';
            }
            
            let styles = 'bg-gray-700 text-gray-500'; // locked
            if (status === 'unlocked') styles = 'bg-purple-600 text-white cursor-pointer hover:bg-purple-500';
            if (status === 'completed') styles = 'bg-green-600 text-white';

            node.className = `level-node w-32 h-32 rounded-full flex flex-col items-center justify-center p-4 text-center ${styles}`;
            node.innerHTML = `
                <div class="font-bold">Chapter ${index + 1}</div>
                <div class="text-xs mt-1">${chapter.title}</div>
            `;
            if (status === 'unlocked') {
                node.onclick = () => startChapter(index);
            }
            nodesContainer.appendChild(node);
        });
    }

    function startChapter(index) {
        current.chapterIndex = index;
        UI.chapterMapView.style.display = 'none';
        UI.chapterView.style.display = 'block';
        renderChapterContent();
    }
    
    function renderChapterContent() {
        const chapter = current.chapters[current.chapterIndex];
        document.getElementById('level-title').innerText = chapter.title;
        document.getElementById('level-content').innerText = chapter.content;
        document.getElementById('challenge-question').innerText = chapter.challenge.question;
        
        const inputArea = document.getElementById('challenge-input-area');
        inputArea.innerHTML = '';
        if (chapter.challenge.type === 'fill-in-the-blank') {
            inputArea.innerHTML = `<input type="text" id="user-answer" class="w-full bg-gray-700 border-2 border-gray-600 rounded-lg p-3 focus:outline-none focus:border-purple-500 transition" placeholder="Type your answer...">`;
        } else if (chapter.challenge.type === 'multiple-choice') {
            const optionsHtml = chapter.challenge.options.map(opt => `<button class="option-btn w-full text-left bg-gray-700 hover:bg-gray-600 p-3 rounded-lg transition" data-value="${opt}">${opt}</button>`).join('');
            inputArea.innerHTML = `<div class="grid grid-cols-1 md:grid-cols-2 gap-4">${optionsHtml}</div>`;
            document.querySelectorAll('.option-btn').forEach(btn => {
                btn.onclick = (e) => {
                    document.querySelectorAll('.option-btn').forEach(b => b.classList.remove('bg-purple-600'));
                    e.currentTarget.classList.add('bg-purple-600');
                };
            });
        }
        document.getElementById('feedback-area').style.display = 'none';
        document.getElementById('action-button').innerText = 'Check Answer';
        document.getElementById('action-button').onclick = checkAnswer;
    }
    
    function checkAnswer() {
         const chapter = current.chapters[current.chapterIndex];
          let userAnswer;
          if (chapter.challenge.type === 'fill-in-the-blank') {
               userAnswer = document.getElementById('user-answer').value.trim();
          } else {
               const selected = document.querySelector('.option-btn.bg-purple-600');
               userAnswer = selected ? selected.dataset.value : '';
          }

          const isCorrect = userAnswer.toLowerCase() === chapter.challenge.answer.toLowerCase();
          const feedbackArea = document.getElementById('feedback-area');
          feedbackArea.style.display = 'block';

          if(isCorrect) {
             feedbackArea.className = 'mt-4 p-4 rounded-lg text-center font-semibold bg-green-500/20 text-green-300';
             feedbackArea.innerText = 'Correct!';
             addXP(chapter.xp);
             
             const progressKey = `${current.subject.id}-${current.difficulty}`;
             if (!playerState.subjectProgress[progressKey]) playerState.subjectProgress[progressKey] = [];
             if (!playerState.subjectProgress[progressKey].includes(current.chapterIndex)) {
                 playerState.subjectProgress[progressKey].push(current.chapterIndex);
             }
             
             document.getElementById('action-button').innerText = 'Back to Chapter Map';
             document.getElementById('action-button').onclick = renderChapterMap;
          } else {
             feedbackArea.className = 'mt-4 p-4 rounded-lg text-center font-semibold bg-red-500/20 text-red-300';
             feedbackArea.innerText = 'Not quite, try again!';
          }
    }
    
    // Event Listeners
    UI.backToMenuBtn.onclick = renderMainMenu;
    UI.backToDifficultyBtn.onclick = () => renderDifficultySelection(current.subject.id);

    // Initial Load
    document.addEventListener('DOMContentLoaded', () => {
        renderMainMenu();
        updateHUD();
    });

</script>
</body>
</html>
"""

# 3. Define the routes for your app
@app.route('/')
def index():
    # This function tells Flask what to do when someone visits the main page.
    # It renders the HTML template and passes the learning data into it.
    return render_template_string(HTML_TEMPLATE, data=E_LEARNING_DATA)


# 4. This is the entry point that starts the entire application
if __name__ == '__main__':
    # Create a pywebview window.
    # It loads the Flask app, which pywebview automatically starts and stops.
    webview.create_window(
        'Echo Gears E-Learning',  # Window Title
        app,                      # The Flask app object (which now has a route defined)
        width=1280,
        height=720
    )
    # Start the GUI event loop. This also starts the Flask server.
    webview.start()