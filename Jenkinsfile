// Pipeline CI/CD: Build -> Test -> Deploy
// Proyecto: aplicación Flask con pruebas pytest, desplegada en un contenedor Docker.
pipeline {
    agent any

    options {
        timestamps()                       // marca de tiempo en cada línea del log
        timeout(time: 10, unit: 'MINUTES') // evita que una ejecución quede colgada
    }

    environment {
        IMAGE_NAME     = 'app-cicd'        // nombre de la imagen de la aplicación
        CONTAINER_NAME = 'app-prueba'      // contenedor del entorno de prueba
        APP_PORT       = '5000'            // puerto publicado en el equipo
    }

    stages {

        stage('Build') {
            steps {
                echo "Construyendo la imagen ${IMAGE_NAME}:${BUILD_NUMBER}"
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }

        stage('Test') {
            steps {
                echo 'Ejecutando pruebas unitarias con pytest dentro de la imagen'
                sh 'docker run --rm ${IMAGE_NAME}:${BUILD_NUMBER} pytest -q'
            }
        }

        stage('Deploy') {
            steps {
                echo "Desplegando en el entorno de prueba (puerto ${APP_PORT})"
                sh '''
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d --name ${CONTAINER_NAME} -p ${APP_PORT}:5000 ${IMAGE_NAME}:${BUILD_NUMBER}
                    sleep 5
                    # Verificación rápida: la aplicación debe responder dentro del contenedor
                    docker exec ${CONTAINER_NAME} python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/').read().decode())"
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline exitoso. Aplicación disponible en http://localhost:${APP_PORT}"
        }
        failure {
            echo 'Pipeline fallido. Revisar el log de la etapa que falló.'
        }
    }
}
