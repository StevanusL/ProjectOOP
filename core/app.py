class App:
    def __init__(self, routes):
        self.routes = routes

    def run(self, route_name, *args):
        """Menjalankan controller berdasarkan nama route"""
        if route_name in self.routes:
            controller_info = self.routes[route_name].split("@")
            controller_name = controller_info[0]
            method_name = controller_info[1]
            
            print(f">>> Menjalankan Route: {route_name}")
            return (controller_name, method_name)
        else:
            print("[ERROR] Route tidak ditemukan.")
            return None