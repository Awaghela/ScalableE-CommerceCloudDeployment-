pipeline {
  agent any

  environment {
    IMAGE_NAME = "ecommerce-api"
    AWS_REGION = "us-east-1"
    // ECR_REPO = "123456789012.dkr.ecr.us-east-1.amazonaws.com/ecommerce-api"
  }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    stage('Lint & Unit Tests') {
      steps {
        sh '''
          cd backend
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          python -c "print('Add lint/test steps here (flake8/pytest).')"
        '''
      }
    }

    stage('Build Docker Image') {
      steps {
        sh '''
          cd backend
          docker build -t ${IMAGE_NAME}:ci .
        '''
      }
    }

    stage('Push to Registry (placeholder)') {
      steps {
        sh '''
          echo "Configure ECR login and push steps here."
          echo "aws ecr get-login-password --region $AWS_REGION | docker login --username AWS --password-stdin $ECR_REPO"
          echo "docker tag ${IMAGE_NAME}:ci $ECR_REPO:latest"
          echo "docker push $ECR_REPO:latest"
        '''
      }
    }

    stage('Deploy (placeholder)') {
      steps {
        sh '''
          echo "Trigger rolling update / ASG instance refresh here."
          ./scripts/deploy_stub.sh
        '''
      }
    }
  }
}
