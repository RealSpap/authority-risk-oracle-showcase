// SPDX-License-Identifier: CC0-1.0
pragma solidity ^0.8.20;
// S8: a wrapped, non-emancipated subname is a trustor in the middle of the path, and the .eth second-level name above it
// is registered again by a third party after the decision. The second-level name is not itself on the path.
import "./Base8107.sol";
import {Coordinator8107} from "./Coordinator8107.sol";

contract UnpinnedParentTest is Base8107 {
    function testS8_parent_registered_again_after_decision() public {
        vm.recordLogs();
        bytes32 g = registerName(name("gate"), G, 5 * YEAR); string memory pl = name("parent"); bytes32 pn = registerName(pl, A, YEAR); bytes32 c = registerName(name("agent"), M, 5 * YEAR); closeBlock();
        wrapName(pl, A); closeBlock();
        vm.prank(A); bytes32 xn = INameWrapper(NAME_WRAPPER).setSubnodeRecord(pn, "x", H, RESOLVER, 0, 0, uint64(vm.getBlockTimestamp()) + 90 days);
        labelOf[xn] = "x"; parentOf[xn] = pn; closeBlock();
        setAddr(c, M, M); endorse(PK_G, g, xn); endorse(PK_H, xn, c); closeBlock();
        openGate(g, true); TrustPath memory p = pathOf3(g, xn, c);
        (bool ok,, Coordinator8107.Record memory rec) = Coordinator8107.decide(reg, p, true, nameProofs(p.nodes), history(), mutation());
        assertTrue(ok, "control: the decision accepts");
        uint256 e = IBaseRegistrar(BASE_REGISTRAR).nameExpires(id(pl));
        vm.warp(e + GRACE + 1); vm.prank(CONTROLLER); IBaseRegistrar(BASE_REGISTRAR).register(id(pl), X, YEAR);
        assertTrue(INameWrapper(NAME_WRAPPER).ownerOf(uint256(xn)) == H, "the non-emancipated subname keeps its holder");
        (bool ex, string memory why) = Coordinator8107.execute(reg, COORD, CTYPE, M, p, rec, mutation());
        console.log(string.concat("OBS|S8|execution=", ex ? "accepts" : "refuses", "|", why));
        assertFalse(ex, "the execution must be refused");
    }
}
