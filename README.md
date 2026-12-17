# AquaWatt – Water and Electricity Budget Calculator

 1. Project Overview

AquaWatt is a water and electricity budget calculator developed as part of my Software Development and Operations project.

The main purpose of the application is to help users estimate their water and electricity expenses, calculate their total utility costs and determine whether they are staying within their budget.

The project combines C programming with a web interface and introduces software development and operations concepts such as testing, containerization, automation and orchestration.

 2. Technologies Used

The following technologies and tools were used during development:

    - C: Used to implement the main calculation logic, including utility costs, budget comparisons and savings.
    - HTML: Used to structure the web interface.
    - CSS: Used to style the application.
    - JavaScript: Used to handle interactions on the website.
    - Docker: Used to containerize the C application.
    - Kubernetes: Used to manage container execution through Jobs and CronJobs.
    - Git and GitHub: Used for version control and project management.
    - GitHub Actions: Used to automate testing through CI workflows.
    - Bash: Used to execute test scripts and automate tasks.

 3. Development Process

I developed AquaWatt in several stages.

    Stage 1: Planning and Implementation

    I started by identifying the problem the application would solve and planning the calculations required for water and electricity expenses.

    I implemented the main calculation logic in C, including budget comparisons, savings calculations and input validation.

    Stage 2: Web Interface

    I created a web interface using HTML, CSS and JavaScript. The goal was to make the calculator easier to use by allowing users to enter their consumption and budget information.

    Stage 3: Testing

    I created a Bash test script to check different calculation scenarios and ensure that the C program handled valid and invalid inputs correctly.

    Stage 4: Docker

    I created a Dockerfile to package the C application into a container.

    I built the Docker image locally and tested running the application inside the container.

    Stage 5: Kubernetes

    I created Kubernetes configuration files to demonstrate container orchestration.

        - Job.yaml: Used to run the AquaWatt calculator as a Kubernetes Job.
        - CronJob.yaml: Created to configure scheduled execution of the application.

    I used Docker Desktop's Kubernetes environment to deploy and test the Job.

    Stage 6: GitHub Actions

    I created GitHub Actions workflows to automate project checks and testing. This allowed me to use continuous integration rather than relying entirely on manual testing.

 4. Docker and Kubernetes Implementation

Docker was used to package the C application and its execution environment into an image.

The main commands used were:

    docker build -t aquawatt .

To run the container:

    docker run --rm aquawatt

Kubernetes was introduced to understand how containerized applications can be managed.

I created a Job configuration to execute the calculator and a CronJob configuration to demonstrate scheduled execution.

I used Docker Desktop as my local Kubernetes environment and verified that the Job completed successfully.

 5. Challenges Faced During Development

During development, I encountered several challenges:

    - Docker configuration: My initial Dockerfile was empty, which prevented the image from building. I corrected the file and successfully built the image.

    - Kubernetes configuration: I encountered errors while configuring the CronJob, particularly with JSON patch syntax. This helped me understand Kubernetes configuration and resource management.

    - Frontend integration: I experienced difficulties getting the website to display calculation results correctly. The form sometimes reset without displaying the expected output, which required further debugging.

    - Git and GitHub: I had to learn how to manage commits, push changes and organise the project repository.

    - Automated testing: I had to account for different input scenarios, including missing arguments, invalid values and negative numbers.

Working through these challenges helped me understand that software development involves more than writing code. It also requires debugging, testing and configuring the environment in which the application runs.

 6. Testing

I created a test script called `test.sh` to test the C calculation program.

The script currently contains nine test cases:

    1. Normal calculation.
    2. Zero consumption.
    3. First water pricing tier.
    4. Second water pricing tier.
    5. Expenses exceeding the budget.
    6. Savings calculation.
    7. Negative input.
    8. Missing arguments.
    9. Invalid input.

All nine tests passed during the last successful test run.

To execute the tests:

    bash test.sh  

 7. Repository and Project Files

The project contains the following main files:

    - aquawatt.c – Main C calculation program.
    - index.html – Web interface.
    - Dockerfile – Docker image configuration.
    - test.sh – Automated test script.
    - Job.yaml – Kubernetes Job configuration.
    - CronJob.yaml – Kubernetes CronJob configuration.
    - .github/workflows/ – GitHub Actions workflow configurations.

 8. What I Learned

Developing AquaWatt gave me practical experience with:

    - Writing and testing a C application.
    - Connecting programming concepts to a practical problem.
    - Creating a web interface.
    - Using Git and GitHub for version control.
    - Building and running Docker containers.
    - Understanding Kubernetes Jobs and CronJobs.
    - Creating automated testing workflows with GitHub Actions.
    - Debugging errors and improving an application through testing.

9. Author

Daisy Karani

Computer Science Student  
Constructor University

AquaWatt was developed as an individual Software Development and Operations project.