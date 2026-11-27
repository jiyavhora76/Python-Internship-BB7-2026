subscribers = {
    "jiya@gmail.com",
    "sanu@gmail.com",
    "aami@gmail.com",
    "sahin@gmail.com"
}

customers = {
    "jiya@gmail.com",
    "aksu@gmail.com",
    "aami@gmail.com",
    "fati@gmail.com"
}

subscribers_only = subscribers - customers

customers_only = customers - subscribers

print("Subscribers who never made a purchase:", subscribers_only)
print("Customers who never subscribed:", customers_only)