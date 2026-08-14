const hre = require("hardhat");

async function main() {
  console.log("Deploying GovTenderChain contracts to Polygon Amoy...");

  const TenderRegistry = await hre.ethers.getContractFactory("TenderRegistry");
  const tenderRegistry = await TenderRegistry.deploy();
  await tenderRegistry.waitForDeployment();
  console.log("TenderRegistry deployed to:", await tenderRegistry.getAddress());

  const BidVault = await hre.ethers.getContractFactory("BidVault");
  const bidVault = await BidVault.deploy();
  await bidVault.waitForDeployment();
  console.log("BidVault deployed to:", await bidVault.getAddress());
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});