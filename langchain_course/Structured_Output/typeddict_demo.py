from typing import TypedDict

class ProductReview(TypedDict):
    product_name : str
    rating : int
    review : set

new_review : ProductReview = {
    "Product_name" : "Wireless Headphones",
    "rating" : 5,
    "review" : "Excellent Product"
}

print(new_review)
