from django.db import models
from django.contrib.auth.models import User
import qrcode
import base64
import io
# Create your models here.


class Qrcode(models.Model):
    class TypeChoices(models.TextChoices):
        TEXT = 'text', 'Text'
        URL = 'url', 'Url'
        
        
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='qr_codes')
    qr_type = models.CharField(max_length=10, choices=TypeChoices.choices)
    content = models.TextField()
    color = models.CharField(max_length=10)
    image_base64 = models.TextField()
    view_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *arg, **kwargs):
        if not self.image_base64:
            self.generate_qr_image()
        super().save(*arg,**kwargs)
        
    
    def generate_qr_image(self):
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(self.content)
        qr.make(fit=True)
        
        image = qr.make_image(fill_color=self.color, back_color='white')
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')  # ✅ save image, not buffer
        buffer.seek(0)
        
        self.image_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        
        
    
    
    
