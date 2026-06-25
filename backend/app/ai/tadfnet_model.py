import torch
import torch.nn as nn
import torch.nn.functional as F
import timm


class FirePreprocess(nn.Module):
    def __init__(self):
        super().__init__()

    def forward(self, x):
        return x


class CSTAFusion(nn.Module):
    def __init__(self, in1, in2, out):
        super().__init__()
        self.conv = nn.Conv2d(in1 + in2, out, kernel_size=1)

    def forward(self, x1, x2):
        x = torch.cat([x1, x2], dim=1)
        return self.conv(x)


class ConvLSTMCell(nn.Module):
    def __init__(self, input_dim, hidden_dim):
        super().__init__()
        self.conv = nn.Conv2d(input_dim, hidden_dim, kernel_size=3, padding=1)

    def forward(self, x, h, c):
        h_new = self.conv(x)
        return h_new, c


class TADFNet(nn.Module):

    def __init__(self, num_classes=3):
        super().__init__()

        self.preprocess = FirePreprocess()

        self.cnn_branch = timm.create_model(
            'convnext_tiny',
            pretrained=False,
            features_only=True
        )

        self.trans_branch = timm.create_model(
            'swin_tiny_patch4_window7_224',
            pretrained=False,
            features_only=True
        )

        self.fusion = CSTAFusion(768, 768, 512)

        self.temporal = ConvLSTMCell(512, 512)

        self.pool = nn.AdaptiveAvgPool2d(1)

        self.classifier = nn.Sequential(
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, num_classes)
        )

    def forward(self, x):

        x = self.preprocess(x)

        cnn_feat = self.cnn_branch(x)[-1]

        trans_feat = self.trans_branch(x)[-1]
        trans_feat = trans_feat.permute(0, 3, 1, 2).contiguous()

        if cnn_feat.shape[-2:] != trans_feat.shape[-2:]:
            trans_feat = F.interpolate(
                trans_feat,
                size=cnn_feat.shape[-2:],
                mode="bilinear",
                align_corners=False
            )

        fused = self.fusion(cnn_feat, trans_feat)

        b, c, h, w = fused.size()

        h0 = torch.zeros(b, c, h, w, device=x.device)
        c0 = torch.zeros(b, c, h, w, device=x.device)

        h1, _ = self.temporal(fused, h0, c0)

        pooled = self.pool(h1).view(b, -1)

        return self.classifier(pooled)