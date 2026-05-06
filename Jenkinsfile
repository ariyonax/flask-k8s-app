pipeline {
    agent any

    environment {
        DOCKERHUB_CREDENTIALS = credentials('dockerhub-creds')
        IMAGE_NAME = 'ariyonax/flask-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Clone Repository') {
            steps {
                echo '===== Cloning Repository ====='
                git branch: 'main',
                    url: 'https://github.com/ariyonax/flask-k8s-app.git'
                echo 'Repository cloned!'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo '===== Building Docker Image ====='
                sh "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} ."
                sh "docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${IMAGE_NAME}:latest"
                echo 'Image built successfully!'
            }
        }

        stage('Push to DockerHub') {
            steps {
                echo '===== Pushing to DockerHub ====='
                sh "echo ${DOCKERHUB_CREDENTIALS_PSW} | docker login -u ${DOCKERHUB_CREDENTIALS_USR} --password-stdin"
                sh "docker push ${IMAGE_NAME}:${IMAGE_TAG}"
                sh "docker push ${IMAGE_NAME}:latest"
                echo 'Image pushed!'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo '===== Deploying to Kubernetes ====='
                sh "kubectl apply -f deployment.yaml"
                sh "kubectl rollout status deployment/flask-app --timeout=60s"
                echo 'Deployed to Kubernetes!'
            }
        }

        stage('Verify Deployment') {
            steps {
                echo '===== Verifying Deployment ====='
                sh "kubectl get pods"
                sh "kubectl get services"
                sh "kubectl get deployments"
                echo 'Verification Complete!'
            }
        }
    }

    post {
        success {
            echo 'PIPELINE SUCCESS! App deployed to Kubernetes!'
        }
        failure {
            echo 'PIPELINE FAILED! Check logs.'
        }
    }
}
