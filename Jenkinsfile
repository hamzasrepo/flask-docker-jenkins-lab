pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                git 'https://github.com/hamzasrepo/flask-docker-jenkins-lab.git'
            }
        }

        stage('Install Dependencies & Test') {
            steps {
                sh '''
                python3 -m venv venv
                . venv/bin/activate
                pip install -r app/requirements.txt
                pip install pytest
                pytest
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t docker-jenkins-lab .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh '''
                docker stop flask-container || true
                docker rm flask-container || true
                docker run -d -p 5001:5000 --name flask-container docker-jenkins-lab 
                '''
            }
        }

    }
}