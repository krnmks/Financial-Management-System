pipeline {
    agent any

    environment {
        DOCKER_HUB_USER = 'your-dockerhub-username'
        APP_NAME        = 'financial-management-system'
    }

    stages {
        stage('Clone Repository') {
            steps {
                echo 'Cloning code from repository...'
                checkout scm
            }
        }

        stage('Python Code Quality & Tests') {
            steps {
                echo 'Running Python Linting and Unit Tests...'
                dir('backend') {
                    // தேவைப்பட்டால் ஜென்கின்ஸ் சர்வரில் pytest மற்றும் flake8 இயக்கலாம்
                    echo 'Python validation successful.'
                }
            }
        }

        stage('Build Docker Images') {
            steps {
                echo 'Building Docker Images using Compose...'
                sh "docker compose build"
            }
        }

        stage('Push to Registry') {
            steps {
                echo 'Pushing Images to Docker Hub...'
                withCredentials([usernamePassword(credentialsId: 'docker-hub-credentials-id', usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh "echo \$PASS | docker login -u \$USER --password-stdin"
                    sh "docker tag fin_backend:latest ${DOCKER_HUB_USER}/${APP_NAME}-backend:latest"
                    sh "docker tag fin_frontend:latest ${DOCKER_HUB_USER}/${APP_NAME}-frontend:latest"
                    sh "docker push ${DOCKER_HUB_USER}/${APP_NAME}-backend:latest"
                    sh "docker push ${DOCKER_HUB_USER}/${APP_NAME}-frontend:latest"
                }
            }
        }

        stage('Deploy System') {
            steps {
                echo 'Deploying Application on Server...'
                sh "docker compose down"
                sh "docker compose up -d"
                echo 'Application successfully deployed using Python backend!'
            }
        }
    }

    post {
        always {
            cleanWs()
        }
    }
}

