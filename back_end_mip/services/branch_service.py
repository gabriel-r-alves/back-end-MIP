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
    
    