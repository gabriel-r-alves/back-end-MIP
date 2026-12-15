from back_end_mip.repositories import BranchNetworkRepository
from back_end_mip.schemas import BranchNetworkPublic


class BranchNetworkService:
    def __init__(self, repository: BranchNetworkRepository) -> None:
        self.repository = repository
    
    def get_networks_grouped_by_branch(self):
        networks = self.repository.get_all_networks()
        
        networks_by_branch = {}
        
        for network in networks:
            if network.branch_id not in networks_by_branch:
                networks_by_branch[network.branch_id] = []

            networks_by_branch[network.branch_id].append(
                BranchNetworkPublic(
                    id=network.id,
                    branch_id=str(network.branch_id),
                    ip_version=network.ip_version,
                    start_readable=network.start_readable,
                    end_readable=network.end_readable,
                    description=network.description,
                    collector_type=network.collector_type
                )
            )
            
        return [
                {
                    "branch_id": branch_id,
                    "networks": networks
                }
                for branch_id, networks in networks_by_branch.items()
            ]

    
    def get_network_by_id(self, network_id):
        network = self.repository.get_by_id(network_id)
        return network
    
    
    def get_all_networks_by_branch_id(self, branch_id):
        networks = self.repository.get_by_filial(branch_id)
        return networks
    
    
    def update_network(self, network_id, network_data) -> None:
        print(network_id, network_data)
        
        network = self.repository.get_by_id(network_id)
        if network is None:
            print('Esta network não existe para atualizar!')
            
        print('Atualizada!')
    
    
    def insert_network(self, network_data)  -> None:
        print(network_data)
        
        network = self.repository.get_by_id(network_data.id)
        if network is not None: # trocar por valição melhor
            print('Ja existe uma rede com esse id!')
            return
        print('Filial adicionada!')
    
    
    def delete_network_by_id(self, network_id) -> None:
        pass
    