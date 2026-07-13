class Controller:
    def render(self, view_name, data):
        """
        Fungsi ini bertugas mengirimkan data ke View.
        Sesuai instruksi, output sementara berbentuk print.
        """
        print(f"\n[ SYSTEM : RENDERING {view_name.upper()} ]")
        print("-" * 30)
        
        if isinstance(data, list):
            for i, item in enumerate(data, 1):
                print(f"{i}. {item}")
        else:
            print(data)
            
        print("-" * 30 + "\n")