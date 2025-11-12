'use client';

import { useState, useEffect } from 'react';

interface CartItem {
  product_id: string;
  name: string;
  price: number;
  quantity: number;
}

export default function CartPage() {
  const [items, setItems] = useState<CartItem[]>([]);

  useEffect(() => {
    const cart = localStorage.getItem('cart');
    if (cart) {
      setItems(JSON.parse(cart));
    }
  }, []);

  const updateQuantity = (productId: string, newQuantity: number) => {
    const updated = items.map(item =>
      item.product_id === productId ? { ...item, quantity: newQuantity } : item
    );
    setItems(updated);
    localStorage.setItem('cart', JSON.stringify(updated));
  };

  const removeItem = (productId: string) => {
    const updated = items.filter(item => item.product_id !== productId);
    setItems(updated);
    localStorage.setItem('cart', JSON.stringify(updated));
  };

  const total = items.reduce((sum, item) => sum + item.price * item.quantity, 0);

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="mx-auto max-w-4xl">
        <h1 className="text-3xl font-bold mb-8">Shopping Cart</h1>
        
        {items.length === 0 ? (
          <div className="bg-white rounded-lg p-8 text-center">
            <p className="text-gray-600">Your cart is empty</p>
            <a href="/products" className="mt-4 inline-block text-blue-600 hover:text-blue-700">
              Continue Shopping
            </a>
          </div>
        ) : (
          <>
            <div className="bg-white rounded-lg shadow">
              {items.map((item) => (
                <div key={item.product_id} className="flex items-center justify-between p-6 border-b">
                  <div>
                    <h3 className="font-semibold">{item.name}</h3>
                    <p className="text-gray-600">${item.price.toFixed(2)}</p>
                  </div>
                  <div className="flex items-center gap-4">
                    <input
                      type="number"
                      min="1"
                      value={item.quantity}
                      onChange={(e) => updateQuantity(item.product_id, parseInt(e.target.value))}
                      className="w-20 border rounded px-2 py-1"
                    />
                    <button
                      onClick={() => removeItem(item.product_id)}
                      className="text-red-600 hover:text-red-700"
                    >
                      Remove
                    </button>
                  </div>
                </div>
              ))}
            </div>

            <div className="mt-6 bg-white rounded-lg p-6 shadow">
              <div className="flex justify-between text-xl font-bold">
                <span>Total:</span>
                <span>${total.toFixed(2)}</span>
              </div>
              <button className="mt-4 w-full bg-green-600 text-white py-3 rounded-lg hover:bg-green-700">
                Proceed to Checkout
              </button>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

