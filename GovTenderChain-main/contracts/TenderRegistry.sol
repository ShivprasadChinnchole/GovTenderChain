// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TenderRegistry {
    struct Tender {
        uint256 id;
        string title;
        string department;
        string ipfsCID;
        uint256 baseAmount;
        uint256 bidCloseAt;
        uint256 revealCloseAt;
        address createdBy;
        bool active;
    }

    uint256 public tenderCount;
    mapping(uint256 => Tender) public tenders;

    event TenderCreated(uint256 indexed id, string title, string ipfsCID);

    function createTender(
        string memory title,
        string memory department,
        string memory ipfsCID,
        uint256 baseAmount,
        uint256 bidCloseAt,
        uint256 revealCloseAt
    ) external returns (uint256) {
        tenderCount++;
        tenders[tenderCount] = Tender(
            tenderCount, title, department, ipfsCID,
            baseAmount, bidCloseAt, revealCloseAt, msg.sender, true
        );
        emit TenderCreated(tenderCount, title, ipfsCID);
        return tenderCount;
    }

    function getTender(uint256 id) external view returns (Tender memory) {
        return tenders[id];
    }

    function deactivateTender(uint256 id) external {
        require(tenders[id].createdBy == msg.sender, "Not authorized");
        tenders[id].active = false;
    }
}