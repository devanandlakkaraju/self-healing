
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Starting FastAPI deployment'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t self-healing:latest .'
            }
        }

        stage('Stop Existing Container') {
            steps {
                sh 'docker rm -f self-healing || true'
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    docker run -d \
                    --name self-healing \
                    -p 8000:8000 \
                    self-healing:latest
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    sleep 5
                    docker ps
                    docker exec self-healing \
                    python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:8000/health').read().decode())"
                '''
            }
        }
    }
}