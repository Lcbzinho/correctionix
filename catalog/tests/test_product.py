import pytest
from catalog.models import Product

@pytest.mark.django_db
def test_create_product():
    product = Product.objects.create(
        title="Produto Autorais",
        description="Descricao autoral",
        price=120
    )
    assert product.title == "Produto Autorais"
    assert product.description == "Descricao autoral"
    assert product.price == 120
    assert product.id is not None
