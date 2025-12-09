import os
import django
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
from tensorflow.keras.models import Sequential
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from sklearn.metrics import precision_score, recall_score, f1_score
from tensorflow.keras.models import load_model
from pathlib import Path

# 设置 Django 环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "animalProject.settings")
django.setup()

# 数据路径
data_path = '动物十大分类/train'
test_data_path = '动物十大分类/valid'

# 参数
batch_size = 16
epochs = 20  # 提高训练的次数，通常训练次数越多，模型效果越好，特别是深度网络
target_size = (224, 224)

# 数据预处理与增强（训练集与验证集使用不同的生成器）
train_datagen = ImageDataGenerator(
    rescale=1. / 255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

# 验证集生成器（不进行数据增强）
val_datagen = ImageDataGenerator(rescale=1. / 255)

# 加载训练集和验证集
train_generator = train_datagen.flow_from_directory(
    data_path,
    target_size=target_size,
    batch_size=batch_size,
    class_mode='categorical',
    shuffle=True
)

val_generator = val_datagen.flow_from_directory(
    test_data_path,
    target_size=target_size,
    batch_size=batch_size,
    class_mode='categorical',
    shuffle=False  # 验证集不需要打乱
)

# 获取一个批量的图像和标签
images, labels = train_generator.next()

# 模型训练
def train_model():
    # 获取当前工作目录
    current_dir = os.getcwd()

    # 定义模型文件的路径，保存在当前目录下
    model_path = Path(current_dir) / "imgPreAnim.h5"

    # 检查模型文件是否存在
    if model_path.exists():
        print("加载已存在的模型...")
        model = load_model(model_path)
    else:
        print("创建新的模型...")
        model = models.Sequential()

        # 增加卷积层和池化层
        model.add(layers.Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 3)))
        model.add(layers.MaxPooling2D(pool_size=(2, 2)))

        model.add(layers.Conv2D(64, (3, 3), activation='relu'))
        model.add(layers.MaxPooling2D(pool_size=(2, 2)))

        # 增加卷积层和池化层（避免过深网络）
        model.add(layers.Conv2D(128, (3, 3), activation='relu'))
        model.add(layers.MaxPooling2D(pool_size=(2, 2)))

        # 增加 Flatten 和 Dropout 层，防止过拟合
        model.add(layers.Flatten())
        model.add(layers.Dropout(0.5))  # Dropout 防止过拟合

        # 增加 Dense 层
        model.add(layers.Dense(128, activation='relu'))
        model.add(layers.Dense(10, activation='softmax'))  # 10 是类别数量

        # 添加 Batch Normalization
        model.add(layers.BatchNormalization())

    # 编译模型
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

    # 设置早停（EarlyStopping）避免过拟合
    early_stopping = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)

    # 设置模型检查点，保存最佳模型
    model_checkpoint = ModelCheckpoint(str(model_path), monitor='val_loss', save_best_only=True, verbose=1)

    # 训练模型
    model.fit(
        train_generator,
        epochs=epochs,
        batch_size=batch_size,
        validation_data=val_generator,
        callbacks=[early_stopping, model_checkpoint]
    )


    # 使用模型进行预测
    predictions = model.predict(val_generator, verbose=1)
    correct_predictions = np.argmax(predictions, axis=1) == np.argmax(val_generator.labels, axis=1)
    accuracy = np.mean(correct_predictions)
    print(f'准确率：{accuracy}')

    # 计算精确率、召回率和F1-score
    y_true = val_generator.labels
    y_pred = np.argmax(predictions, axis=1)

    precision = precision_score(y_true, y_pred, average='weighted')
    recall = recall_score(y_true, y_pred, average='weighted')
    f1 = f1_score(y_true, y_pred, average='weighted')

    print(f'精确率：{precision}')
    print(f'召回率：{recall}')
    print(f'F1-score：{f1}')

    # 保存最终模型
    model.save(model_path)


if __name__ == '__main__':
    train_model()
