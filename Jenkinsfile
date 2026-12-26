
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
