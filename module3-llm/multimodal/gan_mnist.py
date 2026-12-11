"""TIL: GAN으로 MNIST 손글씨 생성하기 (2026-12-09) — 개념 설명은 README.md 참고"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms
import numpy as np
import matplotlib.pyplot as plt


# 상수 설정
Z_DIM = 100          # 잠재 벡터(노이즈)의 길이
BATCH_SIZE = 128
EPOCHS = 15          # 수업에서 실제로 돌린 횟수 (노트북 코드에는 30으로 적혀 있었다, README 참고)
LEARNING_RATE = 0.0002
SAMPLE_SIZE = 15000  # MNIST 6만 장 중 일부만 사용
REAL_LABEL = 0.9     # 편측 라벨 스무딩: 1.0 대신 0.9
FAKE_LABEL = 0.0

## 연산 장치 설정
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# 생성자(Generator) — 노이즈를 받아 28x28 이미지를 만든다
class Generator(nn.Module):
    def __init__(self, z_dim=Z_DIM):
        super(Generator, self).__init__()
        ## ConvTranspose2d는 합성곱의 반대 방향. 작은 특성 맵을 점점 키운다
        self.main = nn.Sequential(
            ### (batch, 100, 1, 1) -> (batch, 128, 4, 4)
            nn.ConvTranspose2d(z_dim, 128, kernel_size=4, stride=1, padding=0, bias=False),
            nn.BatchNorm2d(128),
            nn.ReLU(True),
            ### -> (batch, 64, 7, 7)
            nn.ConvTranspose2d(128, 64, kernel_size=3, stride=2, padding=1, bias=False),
            nn.BatchNorm2d(64),
            nn.ReLU(True),
            ### -> (batch, 32, 14, 14)
            nn.ConvTranspose2d(64, 32, kernel_size=4, stride=2, padding=1, bias=False),
            nn.BatchNorm2d(32),
            nn.ReLU(True),
            ### -> (batch, 1, 28, 28), Tanh로 -1.0 ~ 1.0 범위에 맞춘다
            nn.ConvTranspose2d(32, 1, kernel_size=4, stride=2, padding=1, bias=False),
            nn.Tanh(),
        )

    def forward(self, x):
        ## (batch, 100) 모양으로 들어온 노이즈를 (batch, 100, 1, 1)로 펴준다
        return self.main(x.view(-1, Z_DIM, 1, 1))


# 판별자(Discriminator) — 이미지를 받아 진짜일 확률 하나를 내놓는다
class Discriminator(nn.Module):
    def __init__(self):
        super(Discriminator, self).__init__()
        ## 생성자와 반대로 Conv2d로 이미지를 점점 줄인다
        self.main = nn.Sequential(
            ### (batch, 1, 28, 28) -> (batch, 32, 14, 14)
            nn.Conv2d(1, 32, kernel_size=4, stride=2, padding=1, bias=False),
            nn.LeakyReLU(0.2, inplace=True),
            ### -> (batch, 64, 7, 7)
            nn.Conv2d(32, 64, kernel_size=4, stride=2, padding=1, bias=False),
            nn.BatchNorm2d(64),
            nn.LeakyReLU(0.2, inplace=True),
            ### -> (batch, 1, 1, 1), Sigmoid로 0.0 ~ 1.0 확률
            nn.Conv2d(64, 1, kernel_size=7, stride=1, padding=0, bias=False),
            nn.Sigmoid(),
        )

    def forward(self, x):
        return self.main(x).view(-1, 1)


def load_dataloader():
    """MNIST를 읽어 [-1, 1] 범위로 정규화한 DataLoader를 돌려준다"""
    ## 생성자의 마지막이 Tanh(-1~1)이므로 진짜 이미지도 같은 범위로 맞춰야 한다
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,)),
    ])
    full_dataset = datasets.MNIST(root="./data", train=True, download=True, transform=transform)
    sample_dataset = Subset(full_dataset, indices=range(SAMPLE_SIZE))
    return DataLoader(sample_dataset, batch_size=BATCH_SIZE, shuffle=True)


def train(net_g, net_d, dataloader):
    """판별자와 생성자를 한 배치씩 번갈아 학습한다"""
    criterion = nn.BCELoss()
    optimizer_g = optim.Adam(net_g.parameters(), lr=LEARNING_RATE, betas=(0.5, 0.999))
    optimizer_d = optim.Adam(net_d.parameters(), lr=LEARNING_RATE, betas=(0.5, 0.999))

    print("오차역전파 학습 시작")
    print("-" * 85)

    for epoch in range(1, EPOCHS + 1):
        g_losses, d_losses = [], []
        net_g.train()
        net_d.train()

        for real_images, _ in dataloader:
            batch_size = real_images.size(0)
            real_images = real_images.to(device)

            ## [A] 판별자 학습 — 진짜는 0.9, 가짜는 0.0으로 맞추게 한다
            net_d.zero_grad()

            ### 편측 라벨 스무딩: 정답을 1.0이 아니라 0.9로 둬서 판별자의 독주를 막는다
            labels_real = torch.full((batch_size, 1), REAL_LABEL).to(device)
            output_real = net_d(real_images)
            loss_d_real = criterion(output_real, labels_real)

            noise = torch.randn(batch_size, Z_DIM).to(device)
            fake_images = net_g(noise)
            labels_fake = torch.full((batch_size, 1), FAKE_LABEL).to(device)

            ### detach()로 역전파가 생성자까지 거슬러 올라가는 것을 끊는다
            output_fake = net_d(fake_images.detach())
            loss_d_fake = criterion(output_fake, labels_fake)

            loss_d = loss_d_real + loss_d_fake
            loss_d.backward()
            optimizer_d.step()

            ## [B] 생성자 학습 — 판별자가 1.0이라고 답하게 만드는 것이 목표
            net_g.zero_grad()
            ### 여기서는 detach()를 하지 않는다. 기울기가 생성자까지 가야 생성자가 배운다
            output_fake_for_g = net_d(fake_images)
            loss_g = criterion(output_fake_for_g, torch.ones(batch_size, 1).to(device))
            loss_g.backward()
            optimizer_g.step()

            g_losses.append(loss_g.item())
            d_losses.append(loss_d.item())

        print(f"[에포크 {epoch:2d}/{EPOCHS}] "
              f"생성자(G) 손실: {np.mean(g_losses):.4f} | "
              f"판별자(D) 손실: {np.mean(d_losses):.4f}")

    print("-" * 85)


def show_generated_images(net_g, count=16):
    """학습된 생성자로 이미지를 만들어 4x4 격자로 보여준다"""
    net_g.eval()
    with torch.no_grad():
        test_noise = torch.randn(count, Z_DIM).to(device)
        generated_images = net_g(test_noise).cpu()

    fig, axes = plt.subplots(4, 4, figsize=(6, 6))
    for idx, ax in enumerate(axes.flat):
        ## Tanh로 -1~1에 있는 값을 0~1로 되돌려야 제대로 보인다
        img_raw = (generated_images[idx][0] + 1.0) / 2.0
        ax.imshow(img_raw, cmap="gray")
        ax.axis("off")

    plt.suptitle("Generated MNIST Samples", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("gan_generated_samples.jpg")
    plt.show()


if __name__ == "__main__":
    dataloader = load_dataloader()

    net_g = Generator().to(device)
    net_d = Discriminator().to(device)

    train(net_g, net_d, dataloader)

    print("[이미지 생성 및 matplotlib 시각화]")
    show_generated_images(net_g)
    print("=" * 85)
