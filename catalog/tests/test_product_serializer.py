import pytest
from catalog.serializers import ProductSerializer

@pytest.mark.django_db
def test_product_serializer_roundtrip():
    data = {"title": "Produto Serializado", "description": "Serialização autoral", "price": 89}
    ser = ProductSerializer(data=data)
    assert ser.is_valid(), f"Erros: {ser.errors}"
    product = ser.save()
    assert product.title == data["title"]
    assert product.description == data["description"]
    assert product.price == data["price"]

    out = ProductSerializer(product).data
    assert out["title"] == data["title"]
    assert out["description"] == data["description"]
    assert out["price"] == data["price"]
