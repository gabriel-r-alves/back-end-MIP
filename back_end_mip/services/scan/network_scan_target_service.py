import ipaddress

from back_end_mip.loggin import log_error, log_info
from back_end_mip.domain.dtos import ScanTarget
from back_end_mip.repositories import (
    BranchRepository,
    BranchNetworkRepository
)
from back_end_mip.database.models import BranchNetwork


class NetworkScanTargetService:
    def __init__(
        self, branch_repository: BranchRepository,
        branch_network_repository: BranchNetworkRepository
    ) -> None:
            self.branch_repository = branch_repository
            self.network_repository = branch_network_repository
            
            self.MAX_IPS_PER_NETWORK = 4096


    def targets_scan_networks(self) -> list[ScanTarget]:
        prep_scan_targets = []
        
        log_info("Obtendo filiais do db...")
        branches_db = self.branch_repository.get_all_branches()

        if not branches_db:
            log_error("[X] Lista vazia! Nenhuma filial cadastrada.")
            return prep_scan_targets

        for branch in branches_db:
            log_info(f"Obtendo redes da filial {branch.id} {branch.name}")

            networks = self.network_repository.get_by_filial(branch.id)
            if not networks:
                log_error("[X] Não possui rede cadastrada!")
                continue

            for network in networks:
                if not network.active:
                    continue
            
                ips_to_scan = self.__generate_network_ips(network)
                
                for ip in ips_to_scan:
                    target = ScanTarget(
                        ip=ip,
                        branch_id=int(branch.id),
                        network_id=int(network.id),
                        collector_type=network.collector_type
                    )
                    
                    prep_scan_targets.append(target)
        
        return prep_scan_targets


    def __generate_network_ips(self, network: BranchNetwork) -> list[str]:
        try:
            # Converte os endereços legíveis de volta para objetos de IP
            start_addr = ipaddress.ip_address(network.start_readable)
            end_addr = ipaddress.ip_address(network.end_readable)

            if start_addr.version != end_addr.version:
                log_error(
                    f"[X] Rede {network.id}: IPs de versões diferentes: "
                    f"{start_addr} -> {end_addr}"
                )
                return []

            total_ips = int(end_addr) - int(start_addr) + 1

            if total_ips <= 0:
                log_error(
                    f"[X] Rede {network.id}: range inválido: "
                    f"{start_addr} -> {end_addr}"
                )
                return []

            if total_ips > self.MAX_IPS_PER_NETWORK:
                log_error(
                    f"[X] Rede {network.id}: range muito grande: "
                    f"{start_addr} -> {end_addr} "
                    f"({total_ips} IPs)"
                )
                return []

            log_info(
                f"[SCAN] Rede {network.id} - {network.description}: "
                f"{start_addr} -> {end_addr} "
                f"({total_ips} IPs)"
            )
            
            ips_to_scan = [
                str(ipaddress.ip_address(ip_int))
                for ip_int in range(int(start_addr), int(end_addr) + 1)
            ]

            log_info(f"Lista de {len(ips_to_scan)} IPs criada.")

            
        except Exception as e:
            log_error(
                f"Erro ao processar range da rede {network.id}: {e}"
            )
            return []

        log_info(
            f"Finalizada rede {network.id}."
        )

        return ips_to_scan


    