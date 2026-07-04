from django.db import models



class Brand(models.Model):

    name = models.CharField(
        max_length=100
    )

    slug = models.SlugField()

    def __str__(self):

        return self.name


class Product(models.Model):

    CATEGORY_CHOICES = [

        ('Dress', 'Dress'),

        ('Shoes', 'Shoes'),

        ('Headband', 'Headband'),

    ]

    brand = models.ForeignKey(
        Brand,
        on_delete=models.CASCADE
    )

    name = models.CharField(
        max_length=200
    )

    price = models.FloatField()

    description = models.TextField()

    image = models.ImageField(
        upload_to='products/'
    )

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    def __str__(self):

        return self.name

class Cart(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(
        default=1
    )

    def __str__(self):

        return self.product.name