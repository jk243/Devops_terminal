
pipeline {
    agent any

    environment {
        IMAGE = "assignment-portal:${BUILD_NUMBER}"
    }

    stages {

        stage('Docker Version') {
            steps {
                bat 'docker version'
                bat 'docker compose version'
            }
        }

        stage('Build') {
            steps {
                bat 'docker build -t %IMAGE% .'
            }
        }

        stage('Test with Docker') {
            steps {
                bat '''
                    if not exist test-results mkdir test-results

                    docker run --rm ^
                      -v "%WORKSPACE%\\test-results:/test-results" ^
                      %IMAGE% ^
                      python -m pytest tests -v ^
                      --junitxml=/test-results/docker-results.xml

                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Test with Compose') {
            steps {
                bat 'docker compose run --rm tests'
            }
        }

        stage('Publish Test Results') {
            steps {
                junit allowEmptyResults: false,
                      testResults: 'test-results/*.xml'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    bat '''
                        @echo off
                        echo %DOCKER_TOKEN% | docker login -u %DOCKER_USER% --password-stdin

                        if errorlevel 1 exit /b 1

                        docker tag %IMAGE% %DOCKER_USER%/assignment-submission-portal:build-%BUILD_NUMBER%

                        if errorlevel 1 exit /b 1

                        docker tag %IMAGE% %DOCKER_USER%/assignment-submission-portal:latest

                        if errorlevel 1 exit /b 1

                        docker push %DOCKER_USER%/assignment-submission-portal:build-%BUILD_NUMBER%

                        if errorlevel 1 exit /b 1

                        docker push %DOCKER_USER%/assignment-submission-portal:latest

                        if errorlevel 1 exit /b 1

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                bat 'docker compose up -d --build'
            }
        }
    }

    post {
        always {
            bat 'docker compose rm -f -s tests || exit /b 0'

            archiveArtifacts artifacts: 'test-results/*.xml',
                             allowEmptyArchive: true
        }
    }
}
