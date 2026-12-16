pipeline {
    agent any

    triggers {
        githubPush()
    }

    stages {
        stage('Build Image') {
            when { branch 'main' }
            steps {
                sh 'docker build -t aws-learning .'
            }
        }

        stage('Run Container') {
            when { branch 'main' }
            steps {
                sh 'docker rm -f aws-learning || true'
                sh 'docker run -d --name aws-learning -p 8000:8000 aws-learning'
            }
        }
    }
}
