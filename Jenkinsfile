pipeline {
    agent any

    environment {
        APP_NAME = "devops-sample-app"
        DEPLOY_DIR = "deploy/release"
    }

    stages {
        stage('1. Source Checkout') {
            steps {
                echo 'Checking out source code from Git repository...'
                checkout scm
            }
        }

        stage('2. Build & Dependencies') {
            steps {
                echo 'Setting up Python virtual environment and installing dependencies...'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('3. Continuous Integration - Automated Tests') {
            steps {
                echo 'Running automated unit tests with pytest...'
                sh '''
                    . venv/bin/activate
                    PYTHONPATH=. pytest -v
                '''
            }
        }

        stage('4. Automated Deployment') {
            steps {
                echo 'Packaging and deploying verified build artifacts...'
                sh '''
                    mkdir -p ${DEPLOY_DIR}
                    cp -r app requirements.txt ${DEPLOY_DIR}/
                    echo "Deployed Build #${BUILD_NUMBER} at $(date)" > ${DEPLOY_DIR}/deployment.log
                    ls -la ${DEPLOY_DIR}
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded! Build #${BUILD_NUMBER} deployed cleanly."
        }
        failure {
            echo "Pipeline failed! Deployment aborted."
        }
    }
}