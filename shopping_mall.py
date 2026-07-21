from flask import Flask, render_template_string, request, session, jsonify
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'shopping_mall_secret_key'

# 상품 데이터
PRODUCTS = [
    {"id": 1, "name": "무선 이어폰", "price": 79000, "description": "고음질 무선 이어폰", "image": "🎧"},
    {"id": 2, "name": "스마트워치", "price": 199000, "description": "스포츠 추적 기능", "image": "⌚"},
    {"id": 3, "name": "USB 케이블", "price": 15000, "description": "고속 충전 가능", "image": "🔌"},
    {"id": 4, "name": "휴대용 배터리", "price": 45000, "description": "20000mAh 용량", "image": "🔋"},
    {"id": 5, "name": "마우스", "price": 35000, "description": "무선 마우스", "image": "🖱️"},
    {"id": 6, "name": "키보드", "price": 89000, "description": "기계식 키보드", "image": "⌨️"},
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>쇼핑몰</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f5f5f5;
        }
        
        header {
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        
        .header-content {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .logo {
            font-size: 24px;
            font-weight: bold;
        }
        
        .nav-links {
            display: flex;
            gap: 20px;
        }
        
        .nav-links a {
            color: white;
            text-decoration: none;
            cursor: pointer;
            padding: 8px 15px;
            border-radius: 4px;
            transition: background-color 0.3s;
        }
        
        .nav-links a:hover {
            background-color: #34495e;
        }
        
        .cart-badge {
            background-color: #e74c3c;
            padding: 2px 8px;
            border-radius: 12px;
            font-size: 12px;
            margin-left: 5px;
        }
        
        .container {
            max-width: 1200px;
            margin: 30px auto;
            padding: 0 20px;
        }
        
        .page {
            display: none;
        }
        
        .page.active {
            display: block;
        }
        
        .products-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .product-card {
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            overflow: hidden;
            transition: transform 0.3s, box-shadow 0.3s;
        }
        
        .product-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        .product-image {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 150px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 60px;
        }
        
        .product-info {
            padding: 15px;
        }
        
        .product-name {
            font-size: 18px;
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 5px;
        }
        
        .product-price {
            font-size: 20px;
            color: #e74c3c;
            font-weight: bold;
            margin-bottom: 10px;
        }
        
        .product-description {
            font-size: 14px;
            color: #7f8c8d;
            margin-bottom: 12px;
        }
        
        .btn {
            background-color: #3498db;
            color: white;
            border: none;
            padding: 10px 15px;
            border-radius: 4px;
            cursor: pointer;
            font-size: 14px;
            transition: background-color 0.3s;
            width: 100%;
        }
        
        .btn:hover {
            background-color: #2980b9;
        }
        
        .btn-danger {
            background-color: #e74c3c;
        }
        
        .btn-danger:hover {
            background-color: #c0392b;
        }
        
        .btn-success {
            background-color: #27ae60;
        }
        
        .btn-success:hover {
            background-color: #229954;
        }
        
        .cart-item {
            background: white;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        .cart-item-info {
            flex: 1;
        }
        
        .cart-item-name {
            font-weight: bold;
            margin-bottom: 5px;
        }
        
        .cart-item-price {
            color: #e74c3c;
            font-weight: bold;
        }
        
        .cart-item-qty {
            margin-left: 20px;
            display: flex;
            gap: 10px;
            align-items: center;
        }
        
        .qty-btn {
            width: 30px;
            height: 30px;
            padding: 0;
            font-size: 16px;
        }
        
        .cart-total {
            background: white;
            padding: 20px;
            border-radius: 8px;
            text-align: right;
            margin-top: 20px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        .total-amount {
            font-size: 24px;
            font-weight: bold;
            color: #e74c3c;
            margin-bottom: 15px;
        }
        
        .empty-message {
            text-align: center;
            padding: 40px;
            color: #7f8c8d;
            font-size: 18px;
        }
        
        .order-form {
            background: white;
            padding: 20px;
            border-radius: 8px;
            max-width: 500px;
            margin: 0 auto;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        .form-group {
            margin-bottom: 15px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #2c3e50;
        }
        
        .form-group input {
            width: 100%;
            padding: 10px;
            border: 1px solid #bdc3c7;
            border-radius: 4px;
            font-size: 14px;
        }
        
        .success-message {
            background-color: #d4edda;
            color: #155724;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            text-align: center;
        }
        
        .order-details {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        .order-details h3 {
            margin-bottom: 15px;
            color: #2c3e50;
        }
        
        .order-info-row {
            display: flex;
            justify-content: space-between;
            padding: 10px 0;
            border-bottom: 1px solid #ecf0f1;
        }
    </style>
</head>
<body>
    <header>
        <div class="header-content">
            <div class="logo">🛍️ 쇼핑몰</div>
            <div class="nav-links">
                <a onclick="showPage('shop')">상점</a>
                <a onclick="showPage('cart')">
                    장바구니
                    <span class="cart-badge" id="cartCount">0</span>
                </a>
            </div>
        </div>
    </header>

    <div class="container">
        <!-- 상점 페이지 -->
        <div id="shop" class="page active">
            <h1 style="margin-bottom: 30px; color: #2c3e50;">상품 목록</h1>
            <div class="products-grid" id="productsGrid">
                <!-- JavaScript로 동적 생성 -->
            </div>
        </div>

        <!-- 장바구니 페이지 -->
        <div id="cart" class="page">
            <h1 style="margin-bottom: 30px; color: #2c3e50;">장바구니</h1>
            <div id="cartContent">
                <!-- JavaScript로 동적 생성 -->
            </div>
        </div>

        <!-- 주문 완료 페이지 -->
        <div id="order" class="page">
            <h1 style="margin-bottom: 30px; color: #2c3e50;">주문 완료</h1>
            <div class="success-message">
                ✓ 주문이 완료되었습니다!
            </div>
            <div class="order-details" id="orderDetails">
                <!-- JavaScript로 동적 생성 -->
            </div>
            <div style="text-align: center; margin-top: 20px;">
                <button class="btn" onclick="showPage('shop')">계속 쇼핑하기</button>
            </div>
        </div>
    </div>

    <script>
        let cart = JSON.parse(localStorage.getItem('cart')) || {};
        
        function showPage(pageName) {
            document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
            document.getElementById(pageName).classList.add('active');
        }
        
        function renderProducts() {
            const grid = document.getElementById('productsGrid');
            grid.innerHTML = '';
            
            const products = {{ products | tojson }};
            products.forEach(product => {
                const card = document.createElement('div');
                card.className = 'product-card';
                card.innerHTML = `
                    <div class="product-image">${product.image}</div>
                    <div class="product-info">
                        <div class="product-name">${product.name}</div>
                        <div class="product-price">\\₩${product.price.toLocaleString()}</div>
                        <div class="product-description">${product.description}</div>
                        <button class="btn" onclick="addToCart(${product.id}, '${product.name}', ${product.price})">
                            장바구니에 추가
                        </button>
                    </div>
                `;
                grid.appendChild(card);
            });
        }
        
        function addToCart(id, name, price) {
            if (!cart[id]) {
                cart[id] = { name, price, qty: 0 };
            }
            cart[id].qty++;
            saveCart();
            alert(`${name}이(가) 장바구니에 추가되었습니다.`);
        }
        
        function removeFromCart(id) {
            delete cart[id];
            saveCart();
            renderCart();
        }
        
        function updateQty(id, change) {
            cart[id].qty += change;
            if (cart[id].qty <= 0) {
                removeFromCart(id);
            } else {
                saveCart();
                renderCart();
            }
        }
        
        function saveCart() {
            localStorage.setItem('cart', JSON.stringify(cart));
            updateCartBadge();
        }
        
        function updateCartBadge() {
            const count = Object.values(cart).reduce((sum, item) => sum + item.qty, 0);
            document.getElementById('cartCount').textContent = count;
        }
        
        function renderCart() {
            const content = document.getElementById('cartContent');
            const items = Object.entries(cart);
            
            if (items.length === 0) {
                content.innerHTML = '<div class="empty-message">장바구니가 비어있습니다.</div>';
                return;
            }
            
            let html = '';
            let total = 0;
            
            items.forEach(([id, item]) => {
                const subtotal = item.price * item.qty;
                total += subtotal;
                html += `
                    <div class="cart-item">
                        <div class="cart-item-info">
                            <div class="cart-item-name">${item.name}</div>
                            <div class="cart-item-price">\\₩${item.price.toLocaleString()}</div>
                        </div>
                        <div class="cart-item-qty">
                            <button class="btn qty-btn" onclick="updateQty(${id}, -1)">-</button>
                            <span>${item.qty}</span>
                            <button class="btn qty-btn" onclick="updateQty(${id}, 1)">+</button>
                            <button class="btn btn-danger qty-btn" onclick="removeFromCart(${id})">🗑️</button>
                        </div>
                    </div>
                `;
            });
            
            html += `
                <div class="cart-total">
                    <div class="total-amount">합계: \\₩${total.toLocaleString()}</div>
                    <button class="btn btn-success" onclick="proceedToCheckout(${total})">결제하기</button>
                </div>
            `;
            
            content.innerHTML = html;
        }
        
        function proceedToCheckout(total) {
            const name = prompt('이름을 입력하세요:');
            if (!name) return;
            
            const email = prompt('이메일을 입력하세요:');
            if (!email) return;
            
            const address = prompt('주소를 입력하세요:');
            if (!address) return;
            
            // 주문 완료
            const order = {
                items: cart,
                total: total,
                customer: { name, email, address },
                date: new Date().toLocaleString('ko-KR')
            };
            
            localStorage.setItem('lastOrder', JSON.stringify(order));
            
            // 주문 상세 표시
            let itemsHtml = '';
            Object.entries(order.items).forEach(([_, item]) => {
                itemsHtml += `
                    <div class="order-info-row">
                        <span>${item.name} x ${item.qty}</span>
                        <span>\\₩${(item.price * item.qty).toLocaleString()}</span>
                    </div>
                `;
            });
            
            const orderDetails = document.getElementById('orderDetails');
            orderDetails.innerHTML = `
                <div class="order-info-row">
                    <span><strong>주문번호</strong></span>
                    <span>#${Math.floor(Math.random() * 1000000)}</span>
                </div>
                <div class="order-info-row">
                    <span><strong>주문일시</strong></span>
                    <span>${order.date}</span>
                </div>
                <div class="order-info-row">
                    <span><strong>구매자</strong></span>
                    <span>${order.customer.name}</span>
                </div>
                <div class="order-info-row">
                    <span><strong>이메일</strong></span>
                    <span>${order.customer.email}</span>
                </div>
                <div class="order-info-row">
                    <span><strong>배송주소</strong></span>
                    <span>${order.customer.address}</span>
                </div>
                <div style="margin-top: 20px; padding-top: 20px; border-top: 2px solid #ecf0f1;">
                    ${itemsHtml}
                    <div class="order-info-row" style="border: none; margin-top: 15px;">
                        <span><strong style="font-size: 18px;">총액</strong></span>
                        <span style="font-weight: bold; color: #e74c3c; font-size: 18px;">\\₩${total.toLocaleString()}</span>
                    </div>
                </div>
            `;
            
            cart = {};
            saveCart();
            showPage('order');
        }
        
        // 초기화
        renderProducts();
        renderCart();
        updateCartBadge();
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, products=PRODUCTS)

if __name__ == '__main__':
    print("\n✓ 쇼핑몰 사이트가 시작되었습니다!")
    print("✓ http://localhost:5000 으로 접속하세요\n")
    app.run(debug=True, port=5000)
