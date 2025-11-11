# src/wallet_handler.py
import os
from web3 import Web3
from dotenv import load_dotenv
from src.logger import setup_logger

load_dotenv()
logger = setup_logger("wallet_handler")

RPC_URL = os.getenv("MUMBAI_RPC_URL")
WALLET_ADDRESS = os.getenv("WALLET_ADDRESS")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")

if not RPC_URL:
    logger.error("MUMBAI_RPC_URL not set. Use .env for testnet RPC endpoint.")
w3 = Web3(Web3.HTTPProvider(RPC_URL)) if RPC_URL else None

def send_native_tx(to_address, amount_ether):
    """
    Envoie un transfert natif (MATIC on Polygon). Utiliser seulement sur testnet d'abord.
    """
    if not w3:
        raise RuntimeError("No Web3 provider configured")
    if not PRIVATE_KEY or not WALLET_ADDRESS:
        raise RuntimeError("Wallet credentials not set in environment")
    try:
        nonce = w3.eth.get_transaction_count(WALLET_ADDRESS)
        tx = {
            "to": to_address,
            "value": w3.to_wei(amount_ether, "ether"),
            "gas": 21000,
            "maxPriorityFeePerGas": w3.to_wei("2", "gwei"),
            "maxFeePerGas": w3.to_wei("50", "gwei"),
            "nonce": nonce,
            "chainId": w3.eth.chain_id
        }
        signed = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)
        tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
        logger.info(f"Sent tx {tx_hash.hex()}")
        return tx_hash.hex()
    except Exception as e:
        logger.error(f"Failed to send tx: {e}")
        raise
