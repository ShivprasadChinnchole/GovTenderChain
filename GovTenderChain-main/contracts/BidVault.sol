// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BidVault {
    mapping(uint256 => mapping(address => bytes32)) public commits;
    mapping(uint256 => mapping(address => uint256)) public revealedBids;
    mapping(uint256 => uint256) public bidDeadline;
    mapping(uint256 => uint256) public revealDeadline;
    mapping(uint256 => address) public winner;

    event CommitSubmitted(uint256 indexed tenderId, address indexed bidder);
    event BidRevealed(uint256 indexed tenderId, address indexed bidder, uint256 amount);
    event WinnerDeclared(uint256 indexed tenderId, address indexed winner, uint256 amount);

    function registerTenderDeadlines(
        uint256 tenderId,
        uint256 _bidDeadline,
        uint256 _revealDeadline
    ) external {
        bidDeadline[tenderId] = _bidDeadline;
        revealDeadline[tenderId] = _revealDeadline;
    }

    function submitCommit(uint256 tenderId, bytes32 commitHash) external {
        require(block.timestamp < bidDeadline[tenderId], "Bidding window closed");
        require(commits[tenderId][msg.sender] == bytes32(0), "Already committed");
        commits[tenderId][msg.sender] = commitHash;
        emit CommitSubmitted(tenderId, msg.sender);
    }

    function revealBid(uint256 tenderId, uint256 amount, bytes32 nonce) external {
        require(block.timestamp >= bidDeadline[tenderId], "Reveal window not open yet");
        require(block.timestamp < revealDeadline[tenderId], "Reveal window closed");
        bytes32 recomputed = keccak256(abi.encodePacked(amount, nonce, msg.sender));
        require(recomputed == commits[tenderId][msg.sender], "Hash mismatch - bid rejected");
        revealedBids[tenderId][msg.sender] = amount;
        emit BidRevealed(tenderId, msg.sender, amount);
    }

    function declareWinner(uint256 tenderId, address[] calldata bidders) external {
        require(block.timestamp >= revealDeadline[tenderId], "Reveal window still open");
        uint256 lowestBid = type(uint256).max;
        address lowestBidder;
        for (uint256 i = 0; i < bidders.length; i++) {
            uint256 bid = revealedBids[tenderId][bidders[i]];
            if (bid > 0 && bid < lowestBid) {
                lowestBid = bid;
                lowestBidder = bidders[i];
            }
        }
        require(lowestBidder != address(0), "No valid bids revealed");
        winner[tenderId] = lowestBidder;
        emit WinnerDeclared(tenderId, lowestBidder, lowestBid);
    }
}