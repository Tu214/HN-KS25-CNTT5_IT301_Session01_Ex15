def loyal_customers_ai_goc(buyers, min_orders):

    result = []
    for b in buyers:
        if buyers.count(b) > min_orders and b not in result:
            result.append(b)
    return result


def loyal_customers(buyers, min_orders):

    clean = [b.strip().upper() for b in buyers]   
    result = []
    for b in clean:
        if clean.count(b) >= min_orders and b not in result:  
            result.append(b)
    result.sort()                                  
    return result


if __name__ == "__main__":
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))

