
pipeline {
    agent any

    environment {
        IMAGE = "assignment-portal:${BUILD_NUMBER}"
    }

    stages {

        stage('Docker Version') {
            steps {
                sh 'docker version'
                sh 'docker compose version'
            }
        }

        stage('Build') {
            steps {
                sh 'docker build -t ${IMAGE} .'
            }
        }

        stage('Test with Docker') {
            steps {
                sh '''
                    mkdir -p test-results

                    docker run --rm \
                      -v "$WORKSPACE/test-results:/test-results" \
                      ${IMAGE} \
                      python -m pytest tests -v \
                      --junitxml=/test-results/docker-results.xml
                '''
            }
        }

        stage('Test with Compose') {
            steps {
                sh '''
                    docker compose run --rm tests
                '''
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
                    sh '''
                        SHA=$(git rev-parse --short=7 HEAD)

                        docker tag ${IMAGE} \
                          ${DOCKER_USER}/assignment-submission-portal:${SHA}

                        echo "$DOCKER_TOKEN" | docker login \
                          -u "$DOCKER_USER" --password-stdin

                        docker push \
                          ${DOCKER_USER}/assignment-submission-portal:${SHA}

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker compose up -d --build
                '''
            }
        }
    }

    post {
        always {
            sh 'docker compose rm -f -s tests || true'

            archiveArtifacts artifacts: 'test-results/*.xml',
                             allowEmptyArchive: true
        }
    }
}
