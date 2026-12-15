from back_end_mip.repositories import BranchRepository

class BranchService:
    def __init__(self, repository: BranchRepository) -> None:
        self.repository = repository
    
    def get_all_branches(self):
        branches = self.repository.get_all_branches()
        return branches
    
    
    def get_branch_by_id(self, branch_id):
        branch = self.repository.get_by_id(branch_id)
        return branch        
    
    
    def update_branch(self, branch_id, branch_data) -> None:
        print(branch_id, branch_data)
        
        branch = self.repository.get_by_id(branch_id)
        
        if branch is None:
            print('Esta filial não existe para atualizar!')
        
        print('Atualizada!')
    
    
    def insert_branch(self, branch_data)  -> None:
        print(branch_data)
        
        branch = self.repository.get_by_id(branch_data.id)
        
        if branch is not None:
            print('Ja existe um filial com esse ID!')
            return
        
        print('Filial adicionada!')
    
    
    def delete_by_id(self, branch_id) -> None:
        pass
    