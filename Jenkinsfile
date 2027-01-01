pipeline {
    agent {
        label 'mongodb-python'
    }

    environment {
        MONGODB_DESTINO = 'local'
        MONGODB_URI = 'mongodb://localhost:27017'
        MONGODB_NAME = 'biblioteca27'
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                bat '"%LOCALAPPDATA%\\Python\\pythoncore-3.15-64\\python.exe" --version'
                bat '"%LOCALAPPDATA%\\Python\\pythoncore-3.15-64\\python.exe" -m venv myenv'
                bat 'myenv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                bat 'myenv\\Scripts\\python.exe -m pytest -v'
            }
        }
    }

    post {
        success {
            echo 'Integracion continua ejecutada correctamente'
        }
        failure {
            echo 'Error en la integracion continua'
        }
    }
}