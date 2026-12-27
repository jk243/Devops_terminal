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