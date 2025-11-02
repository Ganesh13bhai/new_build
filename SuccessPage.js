import React from 'react';
import { Link } from 'react-router-dom';

function SuccessPage() {
  return (
    <div className="max-w-md mx-auto text-center p-10 mt-20 bg-white shadow-lg rounded-lg">
      <h1 className="text-3xl font-bold text-green-500 mb-4">Payment Successful!</h1>
      <p className="text-gray-700 mb-6">
        (Demo) Thank you for your purchase. Your order is being processed.
      </p>
      <Link 
        to="/store?mode=retail" 
        className="bg-brand-green text-white font-bold py-3 px-6 rounded-lg"
      >
        Continue Shopping
      </Link>
    </div>
  );
}
export default SuccessPage;
