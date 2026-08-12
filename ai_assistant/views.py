from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def assistant_home(request):

    answer = ""
    question = ""

    if request.method == "POST":

        question = request.POST.get("question", "").strip()
        q = question.lower()

        if not question:
            answer = "Please enter a question first."

        # =========================
        # GREETING
        # =========================

        elif q in ["hi", "hello", "hey", "hii", "hello ai"]:
            answer = (
                "Hello! 👋 I am your AI Learning Assistant.\n\n"
                "You can ask me questions about Python, Java, OOP, "
                "DBMS, SQL, HTML, CSS, Django and programming."
            )

        # =========================
        # PYTHON
        # =========================

        elif "what is python" in q or "define python" in q:
            answer = (
                "🐍 Python\n\n"
                "Python is a high-level, interpreted and general-purpose "
                "programming language. It is known for its simple syntax "
                "and readability.\n\n"
                "Uses:\n"
                "• Web development\n"
                "• Artificial Intelligence\n"
                "• Data Science\n"
                "• Automation\n"
                "• Software development\n\n"
                "Example:\n"
                "print('Hello World')"
            )

        elif "variable" in q:
            answer = (
                "📌 Variable\n\n"
                "A variable is a name used to store a value in a program. "
                "In Python, the data type is automatically determined.\n\n"
                "Example:\n"
                "name = 'Student'\n"
                "age = 18\n"
                "marks = 85.5"
            )

        elif "data type" in q or "datatype" in q:
            answer = (
                "📌 Data Types in Python\n\n"
                "A data type defines the type of value stored in a variable.\n\n"
                "Common Python data types:\n"
                "• int - integer values\n"
                "• float - decimal values\n"
                "• str - text\n"
                "• bool - True or False\n"
                "• list - ordered mutable collection\n"
                "• tuple - ordered immutable collection\n"
                "• set - unordered unique collection\n"
                "• dict - key-value collection\n\n"
                "Example:\n"
                "age = 18\n"
                "name = 'Python'"
            )

        elif "list" in q and "tuple" in q:
            answer = (
                "📌 List vs Tuple\n\n"
                "List:\n"
                "• Ordered\n"
                "• Mutable\n"
                "• Written using [ ]\n\n"
                "Tuple:\n"
                "• Ordered\n"
                "• Immutable\n"
                "• Written using ( )\n\n"
                "Example:\n"
                "my_list = [10, 20, 30]\n"
                "my_tuple = (10, 20, 30)"
            )

        elif "list" in q:
            answer = (
                "📌 List\n\n"
                "A list is an ordered and mutable collection in Python. "
                "It can store multiple values.\n\n"
                "Example:\n"
                "numbers = [10, 20, 30, 40]\n\n"
                "Lists allow operations such as append(), remove(), "
                "insert() and sort()."
            )

        elif "tuple" in q:
            answer = (
                "📌 Tuple\n\n"
                "A tuple is an ordered and immutable collection in Python.\n\n"
                "Example:\n"
                "numbers = (10, 20, 30)\n\n"
                "Once created, tuple elements cannot normally be changed."
            )

        elif "dictionary" in q or "dict" in q:
            answer = (
                "📌 Dictionary\n\n"
                "A dictionary stores data in key-value pairs.\n\n"
                "Example:\n"
                "student = {\n"
                "    'name': 'Student',\n"
                "    'age': 18\n"
                "}\n\n"
                "Keys are used to access their corresponding values."
            )

        elif "set" in q:
            answer = (
                "📌 Set\n\n"
                "A set is an unordered collection of unique elements.\n\n"
                "Example:\n"
                "numbers = {10, 20, 30, 10}\n\n"
                "Duplicate values are automatically removed."
            )

        elif "loop" in q or "for loop" in q or "while loop" in q:
            answer = (
                "🔄 Loops in Python\n\n"
                "A loop is used to execute a block of code repeatedly.\n\n"
                "Main types:\n"
                "• for loop\n"
                "• while loop\n\n"
                "Example:\n"
                "for i in range(5):\n"
                "    print(i)"
            )

        elif "function" in q:
            answer = (
                "📌 Function\n\n"
                "A function is a reusable block of code designed to "
                "perform a specific task.\n\n"
                "Advantages:\n"
                "• Code reusability\n"
                "• Better organization\n"
                "• Easier maintenance\n\n"
                "Example:\n"
                "def add(a, b):\n"
                "    return a + b"
            )

        elif "conditional" in q or "if else" in q:
            answer = (
                "📌 Conditional Statements\n\n"
                "Conditional statements are used to execute code based "
                "on a condition.\n\n"
                "Python provides:\n"
                "• if\n"
                "• elif\n"
                "• else\n\n"
                "Example:\n"
                "if age >= 18:\n"
                "    print('Adult')\n"
                "else:\n"
                "    print('Minor')"
            )

        elif "exception" in q:
            answer = (
                "📌 Exception Handling\n\n"
                "Exception handling is used to handle runtime errors "
                "without abruptly stopping a program.\n\n"
                "Python uses:\n"
                "• try\n"
                "• except\n"
                "• else\n"
                "• finally\n\n"
                "Example:\n"
                "try:\n"
                "    result = 10 / 0\n"
                "except ZeroDivisionError:\n"
                "    print('Cannot divide by zero')"
            )

        elif "module" in q or "package" in q:
            answer = (
                "📌 Module and Package\n\n"
                "A module is a Python file containing functions, classes "
                "or variables.\n\n"
                "A package is a collection of related Python modules.\n\n"
                "Example:\n"
                "import math\n"
                "print(math.sqrt(25))"
            )

        # =========================
        # JAVA
        # =========================

        elif "what is java" in q or "define java" in q:
            answer = (
                "☕ Java\n\n"
                "Java is a high-level, object-oriented programming language. "
                "It is widely used for desktop applications, web applications, "
                "Android development and enterprise software.\n\n"
                "Java follows the principle:\n"
                "'Write Once, Run Anywhere'.\n\n"
                "This is possible because Java programs run on the JVM."
            )

        elif "jvm" in q:
            answer = (
                "📌 JVM\n\n"
                "JVM stands for Java Virtual Machine.\n\n"
                "It executes Java bytecode and allows Java programs to run "
                "on different operating systems.\n\n"
                "JVM is an important part of Java's platform independence."
            )

        elif "jre" in q:
            answer = (
                "📌 JRE\n\n"
                "JRE stands for Java Runtime Environment.\n\n"
                "It provides the environment and libraries required to run "
                "Java applications."
            )

        elif "jdk" in q:
            answer = (
                "📌 JDK\n\n"
                "JDK stands for Java Development Kit.\n\n"
                "It is used to develop Java applications and contains tools "
                "such as the Java compiler along with the JRE."
            )

        # =========================
        # OOP
        # =========================

        elif "oops" in q or "oop" in q:
            answer = (
                "💻 Object-Oriented Programming\n\n"
                "OOP stands for Object-Oriented Programming. It is a "
                "programming approach based on classes and objects.\n\n"
                "Four major concepts are:\n"
                "1. Encapsulation\n"
                "2. Inheritance\n"
                "3. Polymorphism\n"
                "4. Abstraction\n\n"
                "OOP improves code organization, reusability and maintenance."
            )

        elif "inheritance" in q:
            answer = (
                "📌 Inheritance\n\n"
                "Inheritance is an OOP concept in which one class acquires "
                "properties and methods of another class.\n\n"
                "Advantages:\n"
                "• Code reusability\n"
                "• Reduces duplicate code\n"
                "• Supports hierarchical relationships\n\n"
                "Example:\n"
                "class Dog extends Animal {\n"
                "    // inherited members\n"
                "}"
            )

        elif "polymorphism" in q:
            answer = (
                "📌 Polymorphism\n\n"
                "Polymorphism means 'many forms'. It allows the same method "
                "or interface to behave differently in different situations.\n\n"
                "Common Java examples:\n"
                "• Method overloading\n"
                "• Method overriding"
            )

        elif "encapsulation" in q:
            answer = (
                "📌 Encapsulation\n\n"
                "Encapsulation means wrapping data and methods together "
                "inside a class and controlling access to the data.\n\n"
                "It is commonly achieved using private variables and "
                "public getter/setter methods."
            )

        elif "abstraction" in q:
            answer = (
                "📌 Abstraction\n\n"
                "Abstraction means hiding unnecessary implementation details "
                "and showing only the essential features.\n\n"
                "In Java, abstraction can be achieved using abstract classes "
                "and interfaces."
            )

        elif "class" in q and "object" in q:
            answer = (
                "📌 Class and Object\n\n"
                "Class:\n"
                "A class is a blueprint or template for creating objects.\n\n"
                "Object:\n"
                "An object is an instance of a class.\n\n"
                "Example:\n"
                "class Student {\n"
                "    String name;\n"
                "}\n\n"
                "Student s1 = new Student();"
            )

        # =========================
        # DBMS / SQL
        # =========================

        elif "what is dbms" in q or "define dbms" in q:
            answer = (
                "🗄️ DBMS\n\n"
                "DBMS stands for Database Management System.\n\n"
                "It is software used to create, store, organize, retrieve "
                "and manage data in databases.\n\n"
                "Examples:\n"
                "• MySQL\n"
                "• PostgreSQL\n"
                "• Oracle\n"
                "• SQLite"
            )

        elif "database" in q:
            answer = (
                "📌 Database\n\n"
                "A database is an organized collection of data that can "
                "be stored, accessed, updated and managed efficiently.\n\n"
                "Example:\n"
                "A college database can store student names, roll numbers, "
                "courses and marks."
            )

        elif "sql" in q:
            answer = (
                "📌 SQL\n\n"
                "SQL stands for Structured Query Language.\n\n"
                "It is used to communicate with relational databases.\n\n"
                "Common SQL commands include:\n"
                "• SELECT - retrieve data\n"
                "• INSERT - add data\n"
                "• UPDATE - modify data\n"
                "• DELETE - remove data\n"
                "• CREATE - create database objects"
            )

        elif "primary key" in q:
            answer = (
                "🔑 Primary Key\n\n"
                "A primary key is a column or set of columns that uniquely "
                "identifies each record in a table.\n\n"
                "Important properties:\n"
                "• Values must be unique\n"
                "• It cannot normally contain NULL values\n\n"
                "Example:\n"
                "Student_ID can be used as a primary key."
            )

        elif "foreign key" in q:
            answer = (
                "🔗 Foreign Key\n\n"
                "A foreign key is a field that creates a relationship "
                "between two database tables.\n\n"
                "It generally refers to the primary key of another table."
            )

        elif "normalization" in q:
            answer = (
                "📌 Normalization\n\n"
                "Normalization is the process of organizing database tables "
                "to reduce data redundancy and improve data integrity.\n\n"
                "Common normal forms include:\n"
                "• 1NF\n"
                "• 2NF\n"
                "• 3NF"
            )

        # =========================
        # HTML
        # =========================

        elif "what is html" in q or "define html" in q:
            answer = (
                "🌐 HTML\n\n"
                "HTML stands for HyperText Markup Language.\n\n"
                "It is used to create the structure and content of web pages.\n\n"
                "Common HTML elements include:\n"
                "• headings\n"
                "• paragraphs\n"
                "• links\n"
                "• images\n"
                "• forms\n"
                "• tables"
            )

        elif "html tag" in q or "tags in html" in q:
            answer = (
                "📌 HTML Tags\n\n"
                "HTML tags are keywords enclosed in angle brackets that "
                "define elements on a web page.\n\n"
                "Examples:\n"
                "<h1>Heading</h1>\n"
                "<p>Paragraph</p>\n"
                "<a>Link</a>"
            )

        elif "html form" in q or "form in html" in q:
            answer = (
                "📌 HTML Form\n\n"
                "An HTML form is used to collect input from users.\n\n"
                "Common form elements include:\n"
                "• input\n"
                "• textarea\n"
                "• select\n"
                "• button\n\n"
                "Forms are commonly used for login, registration and search."
            )

        # =========================
        # CSS
        # =========================

        elif "what is css" in q or "define css" in q:
            answer = (
                "🎨 CSS\n\n"
                "CSS stands for Cascading Style Sheets.\n\n"
                "It is used to style and design web pages.\n\n"
                "CSS controls:\n"
                "• Colors\n"
                "• Fonts\n"
                "• Spacing\n"
                "• Layout\n"
                "• Borders\n"
                "• Responsive design"
            )

        elif "css selector" in q or "selectors in css" in q:
            answer = (
                "📌 CSS Selectors\n\n"
                "CSS selectors are used to select HTML elements for styling.\n\n"
                "Common selectors:\n"
                "• Element selector\n"
                "• Class selector\n"
                "• ID selector\n\n"
                "Example:\n"
                ".button {\n"
                "    padding: 10px;\n"
                "}"
            )

        elif "box model" in q:
            answer = (
                "📦 CSS Box Model\n\n"
                "The CSS box model describes how space is calculated around "
                "an HTML element.\n\n"
                "It consists of:\n"
                "1. Content\n"
                "2. Padding\n"
                "3. Border\n"
                "4. Margin"
            )

        # =========================
        # DJANGO
        # =========================

        elif "what is django" in q or "define django" in q:
            answer = (
                "🟢 Django\n\n"
                "Django is a high-level Python web framework used to build "
                "secure and maintainable web applications quickly.\n\n"
                "Important Django components include:\n"
                "• Models\n"
                "• Views\n"
                "• Templates\n"
                "• URLs\n"
                "• Admin panel"
            )

        elif "django model" in q or "models in django" in q:
            answer = (
                "📌 Django Model\n\n"
                "A Django model is a Python class that represents data "
                "stored in a database.\n\n"
                "Models are used to define database tables and their fields.\n\n"
                "Example:\n"
                "class Student(models.Model):\n"
                "    name = models.CharField(max_length=100)"
            )

        elif "django view" in q or "views in django" in q:
            answer = (
                "📌 Django View\n\n"
                "A Django view contains the logic that processes a request "
                "and returns a response.\n\n"
                "A view can render an HTML template or return other responses."
            )

        elif "django template" in q or "templates in django" in q:
            answer = (
                "📌 Django Template\n\n"
                "A Django template is an HTML file containing dynamic "
                "template syntax.\n\n"
                "It is used to display data received from views."
            )

        elif "django url" in q or "urls in django" in q:
            answer = (
                "📌 Django URLs\n\n"
                "Django URL configuration maps browser URLs to the "
                "appropriate view functions.\n\n"
                "Example:\n"
                "path('courses/', views.course_list, name='course_list')"
            )

        # =========================
        # PROGRAMMING BASICS
        # =========================

        elif "algorithm" in q:
            answer = (
                "📌 Algorithm\n\n"
                "An algorithm is a step-by-step procedure used to solve "
                "a particular problem or perform a task.\n\n"
                "A good algorithm should be clear, finite and effective."
            )

        elif "compiler" in q:
            answer = (
                "📌 Compiler\n\n"
                "A compiler translates source code written in a programming "
                "language into machine code or another executable form.\n\n"
                "It generally reports errors during compilation."
            )

        elif "interpreter" in q:
            answer = (
                "📌 Interpreter\n\n"
                "An interpreter executes program instructions by translating "
                "them at runtime.\n\n"
                "Python is commonly described as an interpreted language."
            )

        elif "array" in q:
            answer = (
                "📌 Array\n\n"
                "An array is a data structure used to store multiple values "
                "of the same or related type in a sequence.\n\n"
                "Arrays allow elements to be accessed using an index."
            )

        elif "recursion" in q:
            answer = (
                "📌 Recursion\n\n"
                "Recursion is a programming technique in which a function "
                "calls itself to solve a smaller version of the same problem.\n\n"
                "A recursive function needs a base condition to stop."
            )

        # =========================
        # DEFAULT
        # =========================

        else:
            answer = (
                "🤖 I can help with many educational programming topics.\n\n"
                "Try questions such as:\n"
                "• What is Python?\n"
                "• What is inheritance?\n"
                "• Explain polymorphism.\n"
                "• What is DBMS?\n"
                "• What is a primary key?\n"
                "• What is HTML?\n"
                "• What is CSS?\n"
                "• What is Django?\n"
                "• What is a variable?\n"
                "• Explain exception handling.\n"
                "• What is encapsulation?\n"
                "• What is normalization?"
            )

    return render(
        request,
        "ai_assistant.html",
        {
            "question": question,
            "answer": answer,
        }
    )
