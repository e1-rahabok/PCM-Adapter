# Templates and Content Libraries

vSphere has two kinds of template: a VM in the inventory and a package in a **content library**. What they are, how they differ and how they relate is Agent E2's knowledge: [Templates and content libraries](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/architecture/templates-and-content-libraries.md).

The VMware vCenter adapter of VCF Operations shows only the first kind, as an ordinary VirtualMachine. The VCF vCommunity Adapter adds three object types of its own, so both kinds can be seen and reported on. How they are built is described in [Template and Content Library Design](../development-guide/template-and-library-design.md), and the keys they publish are in [Metrics and Properties](../reference/metrics-and-properties.md).

| Kind | Object the adapter adds |
| :--- | :--- |
| VM template (inventory) | **VM Template**, next to the VirtualMachine of the vCenter adapter |
| OVF and OVA template (library item) | **Library Item**, in its **Content Library** |
| Content library, local or subscribed | **Content Library** |

The adapter cannot show which template a VM came from: vSphere does not record the link on the VM, and VCF Operations does not store it. See [Still open](../development-guide/template-and-library-design.md#still-open).
