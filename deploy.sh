cat > deploy.sh << 'EOF'
#!/bin/bash

# Переменные
IMAGE_NAME="password-generator"
DOCKER_USERNAME="bocha47"  # ЗАМЕНИТЕ НА ВАШ НИК!
VERSION="latest"

echo "🔨 Сборка Docker образа..."
docker build -t $IMAGE_NAME:$VERSION .

echo "🏷️ Тегирование образа..."
docker tag $IMAGE_NAME:$VERSION $DOCKER_USERNAME/$IMAGE_NAME:$VERSION

echo "📤 Отправка на Docker Hub..."
docker push $DOCKER_USERNAME/$IMAGE_NAME:$VERSION

echo "✅ Готово! Образ отправлен: $DOCKER_USERNAME/$IMAGE_NAME:$VERSION"
echo ""
echo "🌐 На сервере выполните:"
echo "  docker pull $DOCKER_USERNAME/$IMAGE_NAME:$VERSION"
echo "  docker run -d -p 5000:5000 --name password-gen $DOCKER_USERNAME/$IMAGE_NAME:$VERSION"
EOF

chmod +x deploy.sh