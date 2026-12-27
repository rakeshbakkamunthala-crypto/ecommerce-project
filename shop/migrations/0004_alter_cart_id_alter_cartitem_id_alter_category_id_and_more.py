
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('shop', '0003_productvariant_cartitem_variant_orderitem_variant_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='productvariant',
            name='size',
            field=models.CharField(
                max_length=10,
                choices=[
                    ('S', 'Small'),
                    ('M', 'Medium'),
                    ('L', 'Large'),
                    ('XL', 'Extra Large'),
                    ('XXL', 'Double XL'),
                    ('28', '28'),
                    ('30', '30'),
                    ('32', '32'),
                    ('34', '34'),
                    ('36', '36'),
                    ('6', 'UK 6'),
                    ('7', 'UK 7'),
                    ('8', 'UK 8'),
                    ('9', 'UK 9'),
                    ('10', 'UK 10'),
                ],
                blank=True,
            ),
        ),
    ]
