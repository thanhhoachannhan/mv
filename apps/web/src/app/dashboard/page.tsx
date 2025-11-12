export default function DashboardPage() {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="mx-auto max-w-7xl">
        <h1 className="text-3xl font-bold mb-8">Dashboard</h1>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="rounded-lg bg-white p-6 shadow">
            <h3 className="text-lg font-semibold mb-2">Total Orders</h3>
            <p className="text-3xl font-bold text-blue-600">0</p>
          </div>
          
          <div className="rounded-lg bg-white p-6 shadow">
            <h3 className="text-lg font-semibold mb-2">Total Products</h3>
            <p className="text-3xl font-bold text-green-600">0</p>
          </div>
          
          <div className="rounded-lg bg-white p-6 shadow">
            <h3 className="text-lg font-semibold mb-2">Revenue</h3>
            <p className="text-3xl font-bold text-purple-600">$0</p>
          </div>
        </div>
        
        <div className="mt-8 rounded-lg bg-white p-6 shadow">
          <h2 className="text-xl font-bold mb-4">Recent Orders</h2>
          <p className="text-gray-500">No orders yet</p>
        </div>
      </div>
    </div>
  );
}

