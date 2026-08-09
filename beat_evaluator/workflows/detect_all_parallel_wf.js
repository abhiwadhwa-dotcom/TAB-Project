export const meta = {
  name: 'detect-all-parallel',
  description: 'Base detection for a batch of scripts. Pass script list as args, or edit scripts array below. Workflow engine caps concurrency automatically.',
  phases: [
    { title: 'Detect', detail: 'N agents in parallel (one per script); Workflow engine caps concurrency at ~10 automatically' },
    { title: 'Update', detail: 'Merge results into inventory.json and re-upload Google Sheet' }
  ]
}

// ═══════════════════════════════════════════════════════════════
// HOW TO USE FOR A NEW SHOW
// ═══════════════════════════════════════════════════════════════
// Option A — pass script list as args at launch (no file edit needed):
//   Workflow({ scriptPath: '...', args: [
//     { "code": "SHOW001", "file_id": "GOOGLE_DRIVE_FILE_ID" },
//     { "code": "SHOW002", "file_id": "GOOGLE_DRIVE_FILE_ID" },
//   ]})
//
// Option B — edit the scripts array below (clear TAB data, paste new show's data)
//
// Data source for new show: inventory.json, status = 'TBD'
//   Required fields per script: code (string), file_id (Google Drive file ID string)
//   Get file_id from: the show's script CSV column D or equivalent
// ═══════════════════════════════════════════════════════════════

const SINGLE_RESULT_SCHEMA = {
  type: 'object',
  properties: {
    code: { type: 'string' },
    base: { type: 'string' },
    q1_pct: {}
  },
  required: ['code', 'base', 'q1_pct']
}

const scripts = (args && args.length > 0) ? args : [
  // ── TAB (The Alpha's Bride) historical instance — replace with new show's data ──
  {"code":"RCPI1905","file_id":"1j9owK2Gyvnt-aBWyCRmufy6tim9Z28yZpy0gGCC53H0"},
  {"code":"RCPI1906","file_id":"1z-qj6EniX-xeulEzOQTKym6Yk4DbQGZr785ED174IfA"},
  {"code":"RCPI1937","file_id":"18e9Te4092Y-ZgKrSZM1sfUEoHq-zRJljp_tLMHMcOHE"},
  {"code":"RCPI1943","file_id":"1yf_7pM0cpYwiufnvBv4t7lVjHaNhGnIpeeQGct42hJQ"},
  {"code":"RCPI2017","file_id":"15LuWbq-N__SxOz-ucfeB4HqkTMUBxvQ1YxknpK_07S0"},
  {"code":"RCPI2019","file_id":"1Yc-hYRelbIaRAT3FwZoWca5-nmOlzYgA_1P-Bz770ok"},
  {"code":"RCPI2055","file_id":"1MA9iNima9_PKf_48uf_Y9PDKFsOzJYzy8Xtjn-idqhc"},
  {"code":"RCPI2057","file_id":"16qpHSnR9A62rUDgbGeLZONthawZmGPzyoMz-0CryoHI"},
  {"code":"RCPI2063","file_id":"1ViRgdrPjz2C56oirdmz8xe3XMhNSGcI1zyYPiISA4oU"},
  {"code":"RCPI2064","file_id":"1TLHPQm9r0zSZVjHJYKeD7UNT6V84aXlbpsowbg7nVTI"},
  {"code":"RCPI2065","file_id":"1MijixHrVZFXh0ryJJDVEAb6_skG1idxQXj4Jn6AwdDw"},
  {"code":"RCPI3612","file_id":"1nZ7Acq0m-SH9zLEtfbvCuiYA2m73NlhGQtA5OY2XkGQ"},
  {"code":"RCPI4272","file_id":"1t4Nl6WmID5216XR3vDW0kT6vsxXTgXqA4uBiRjE0Rik"},
  {"code":"RCPI4343","file_id":"1XeRbuZv-kHJJ8xLVxJoG1CFowMLuetr5j-3YjddKHW4"},
  {"code":"RCPI4350","file_id":"1_N6yMdh09H484IVzCwvZwjd9hIa6WMuTjDXZ0ukVKCY"},
  {"code":"RCPI4397","file_id":"1T-Y7OIgOi4w8whYQht_YLDGAZIxlFxgeDzqshzRnCL0"},
  {"code":"RCPI4398","file_id":"1eMW2MJxqT1NBob-4aiLiu5Mdt8mMrSm-cxY-HNH52wk"},
  {"code":"RCPI4414","file_id":"19eZ6Fvmg8IE48Y58lA_YdMzlpVKuHD17erndLj7cygc"},
  {"code":"RCPI4435","file_id":"1BmLBTTr2TcuB_In5JO28DOmboQ5Db6DOoQfcuVrkWcs"},
  {"code":"RCPI4466","file_id":"1k_V5hM69JL88LpntiPVb48SgJ-nWlkLtho21klxmG6o"},
  {"code":"RCPI4498","file_id":"1CogFPvR3L3gf9TE-XjfXBbk2oIaVxDOSxFQuRmGK4cA"},
  {"code":"RCPI4561","file_id":"1EYLSsfZ02RMzXn37nk4qs0mQ0Fvzvia-5ROREv1r8ZA"},
  {"code":"RCPI4624","file_id":"1cA-MIeo1vG8J8HqAKzbKdNdAUFl9mRs0w-UaTfnykMw"},
  {"code":"RCPI4629","file_id":"1V1tB3zDZmcJrs18fRTlV4NeI6cJqDM8QMLJGjqTricc"},
  {"code":"RCPI4640","file_id":"1jDrps5YAxfD9CnWGCtDV06gdwTRqBxCz0gXdQVtYwmk"},
  {"code":"RCPI4641","file_id":"1QGW013Nb9udSHdDe2FlYGDau5mnJXyu3S4wO9bwIDXY"},
  {"code":"RCPI4643","file_id":"1VegMESh5RdaS7aIMCCORBn54L85-L85TgNyfhvnLdrQ"},
  {"code":"RCPI4647","file_id":"1D3ovjR4DVQ2aSX_B5DE0mes6FsRK6BfUtE7C-e48BZ8"},
  {"code":"RCPI4672","file_id":"198-o0Y76wkbQqnxX9Mc926PU5WOWpBIyc22GgIdg_Z0"},
  {"code":"RCPI4673","file_id":"1NBn4Btv5FQd_0fqwRfYJLqS169hou06meJ2ygAb1w38"},
  {"code":"RCPI4709","file_id":"1DyoUQUsy9q3aosl_2CIQQ-lB2JAzvjfWofdWbrMU3nc"},
  {"code":"RCPI4715","file_id":"1GgL9wwFgPLrXuHrluEgXYh0PgELTlYHacd8uTXrf9vg"},
  {"code":"RCPI4751","file_id":"1ZjPH8S4ZKUB-zx0SjPSsPP3KiEOSyDn7OFSsu7H7Ryo"},
  {"code":"RCPI4785","file_id":"1-PAGI9qOWDQ-GMGNQYckCRGsNDJQFVbEGnoYdbyiPUA"},
  {"code":"RCPI4830","file_id":"1DjSShHAMo6R97Tx8RjFskkNiHMnK4wS2Q8smUftJjaA"},
  {"code":"RCPI4832","file_id":"1ivsVG3bHiJGKhqcJONw3ftxOWWE-qnagMWD84DJME9w"},
  {"code":"RCPI4869","file_id":"13WOS0e8AzxpWEUeH-LZWy79LiHu-bfkuzvogkanhtoY"},
  {"code":"RCPI4877","file_id":"15Kncd9h4VZuvIbxS20JPNYWX7nno01HC3yT8v9vvuxk"},
  {"code":"RCPI4907","file_id":"10NUQFiNEecwYB0oM-3JN-xCvOJImA0PkaYkhhvAyt_0"},
  {"code":"RCPI4929","file_id":"19UGGd0bWCZc1L245Qjph8DTBTnu_06gyKQfB9KS1XNI"},
  {"code":"RCPI4952","file_id":"18EG5AW-M1OLYAqOAvoE9d2AO4M1uMOl1m9lX3p2JOu0"},
  {"code":"RCPI4982","file_id":"1HgcriaMzjKrcQ2M3tghNObqzkkCeqD0qb135_COfwWw"},
  {"code":"RCPI4986","file_id":"1JFyxNKy42kGjGRQWNnx34vFyYIsgdU45Y8N3E6XrxO4"},
  {"code":"RCPI5024","file_id":"1Qb3foBILvc_jNu3rEib8QLFHax8aKSHT536FOOC87iE"},
  {"code":"RCPI5030","file_id":"1JEfFMKSfmSWmNBaneg7M-hUg9h-OIB0hpMp7HzZdNY0"},
  {"code":"RCPI5034","file_id":"1Olri_9YQjTzsLgxVLrF1p1nEMwkacVGXLDWuIZstMc8"},
  {"code":"RCPI5078","file_id":"1vN0I7C3NWVGITHG4FnFaCGtqlnHcKiZ3eSSrPUQlm8E"},
  {"code":"RCPI5080","file_id":"1HSEmQtbesu9f7NaI5htCBth4BIAIpdoq0D3BiDwU0ZE"},
  {"code":"RCPI5106","file_id":"1lt_9VGm_U6oargrpp1EHO8s4ZmmW_glXMyz7tboWSos"},
  {"code":"RCPI5121","file_id":"1TK7bi3UdUt0ozrUDQYRsU5RKe12rK70jqY990gMKv88"},
  {"code":"RCPI5122","file_id":"1d97czHDkTduilTBB9cTT-3Q-VvyS7ENh_JRcQrCr670"},
  {"code":"RCPI5125","file_id":"1ffY_-M2X2Dgg8ctECRLPXkjRvBtzOksZ59lKHSCd0ZU"},
  {"code":"RCPI5142","file_id":"1Ct-SVtO1KQ8Hr2GuiH-xu3hpwhYgh0SBUU_0PdHGz8o"},
  {"code":"RCPI5163","file_id":"1-jSTdQ-8_1EI1bTzKYZkUCCvMvLW6AUCVjduCGrjQh0"},
  {"code":"RCPI5165","file_id":"1kq4jFHzUnKOCJW_lxlk_QcslOT0epS-lnvLsc9mQ1gc"},
  {"code":"RCPI5193","file_id":"1jiwcDWRGARAfCtb6WBtUFceHNLy-jS24j7cjn9lzRiI"},
  {"code":"RCPI5220","file_id":"1J07uV_pdOxBXhfcWXTbzAdXpgjK9LhdBck-2qdDZO5c"},
  {"code":"RCPI5245","file_id":"1ArojwG6XN14GzaBA6AWet0UHvrGJ9FhZtOefQxoCsf4"},
  {"code":"RCPI5256","file_id":"1Yfd9Y7JF9T88k7tyEJhoJI_FNxZNukerDeE9Va0zCAw"},
  {"code":"RCPI5290","file_id":"1cJyxSidizeq9wjhCVLnewy67rD6ma9TueKgDKahhGw0"},
  {"code":"RCPI5306","file_id":"1pq8v6BaequaStUKvYyBZ77_1q52MU8gCfssCjr4lV5E"},
  {"code":"RCPI5311","file_id":"13XkabNdMKMDpiqWtglkPjtfMqov7zsFBmUeEO7AcmF4"},
  {"code":"RCPI5330","file_id":"1mIZYXCVikHnMGZdz-kmur1RjRrfuVWjoGwhiuuq2E3U"},
  {"code":"RCPI5335","file_id":"1nfex9DFNliqZ7J2lsbgNr93to3RiqeCTxraDk_AsMyE"},
  {"code":"RCPI5344","file_id":"1qx5ZLMckcCXOrTDO5agDV5ozP_BtYnmtku5Df0f63DA"},
  {"code":"RCPI5345","file_id":"1n-fVOeHOEVGu1_809gIeWeqNgdqy3wZiuk7IuTZCFnQ"},
  {"code":"RCPI5346","file_id":"1ZysU984uhAYi-ScLd9nXGT9kR87bKS1GP_WOl6CD3rE"},
  {"code":"RCPI5363","file_id":"1CyVQNBDNSjQ1w6Yb4jMWlbwnMzFiCeYejBUE13GY1kM"},
  {"code":"RCPI5368","file_id":"1p7HZlQtA_b_U0POzTkYVs4rPZULtZxYx2_R74hz_H94"},
  {"code":"RCPI5396","file_id":"1p8oaDlXVw4ItCaQ55ziIUrHENMghyTFZasfAx4a1ACE"},
  {"code":"RCPI5397","file_id":"18GXmfs19dTF_vOIJlMn1QCc-xnJI-WWjIDREtXeGv1Q"},
  {"code":"RCPI5402","file_id":"1XwpGHBcBuf8IAkIUfEBgx4HJlCZfaxvvKZv05iuG34A"},
  {"code":"RCPI5430","file_id":"1z3ONiCfvSy8wWPS9Q87CabXB081oXn61wpdLb-XHUKI"},
  {"code":"RCPI5435","file_id":"1pA7vl-NsAnsDKUs8x9UNswIUjXM3953K"},
  {"code":"RCPI5438","file_id":"1kteVTIbFBZbBGJ8m2bS4CKl6EYnateE8-48AmLhdLc0"},
  {"code":"RCPI5443","file_id":"1LtjrrZsyDNXMPKD_FZmsZG65x3qzdV3iAhTbhQTORIE"},
  {"code":"RCPI5461","file_id":"1O42aG-1bLVVUTQ2q_jKUGSx8_oV6xniG8ge1bdhFq1Y"},
  {"code":"RCPI5482","file_id":"1Ld4MW2J6T_9oNuhzDGOB6xCkbt49o16wkNX0_Vp97Vs"},
  {"code":"RCPI5501","file_id":"1pQCm_Qx2chLneOypBoqwaxPiUUf3aIDWrNGvLMLXf9s"},
  {"code":"RCPI5509","file_id":"1jLGv8nSBFmod3xWOV_Bt8t3j8qAFtqiLgc_LNLSRG10"},
  {"code":"RCPI5510","file_id":"1kYh8QrqM9iWwWMn58kUP0h0c922H7Wt-QfzNj_zdmCQ"},
  {"code":"RCPI5511","file_id":"1w6JVnla1Vn9Y87dx1rcoaEhPKV9EBt8ium1dxVqHPAk"},
  {"code":"RCPI5552","file_id":"1thm1Z9DESSTyNs-jeU5IgY2a0AYT8vOQc1d1r1kgU2s"},
  {"code":"RCPI5554","file_id":"15pb0QTFMr8TLPuX7Xk2LeKjGcf_F8EDs2mF8NTXDUTQ"},
  {"code":"RCPI5555","file_id":"1v49aF10xL0zshOhR7q2JruWPnsUcdNkhio6zJS1NBUg"},
  {"code":"RCPI5563","file_id":"14LRaAEShnTUyIITJuee6JE39pqzNWvuz3Z0J2fAm3OA"},
  {"code":"RCPI5605","file_id":"1iO_N3SSFjvMUaOrW-CQWbJFdiR_Jqm7-79Su2_jJ1v4"},
  {"code":"RCPI5606","file_id":"1DenrB3v0ZxwYirweD4hMxZeuZONPsfikowVhTbaAwYw"},
  {"code":"RCPI5634","file_id":"11NbIfBp3nbIcBexOwlbGg-9-BCToxQIIIJn8zXsOPKg"},
  {"code":"RCPI5650","file_id":"1ib3prJHKL7KIYVWHalCTIGO-V5CT1RRnVlmtNySlVgg"},
  {"code":"RCPI5688","file_id":"1Zf7VRvgQM74vOwzsm7gEnlYJvZhAa3E3etocww2_H9U"},
  {"code":"RCPI5689","file_id":"1ntZVv977vqrZ30SfRNNqgWUG-RpRUaj6ZvzddPl2g28"},
  {"code":"RCPI5690","file_id":"1TkXBz1uYKmWhOZvKSJ7Uhw0ch7IiIMJwLaJWmaKGclY"},
  {"code":"RCPI5691","file_id":"1x1Fyd3eHpywHcnh9mIpoakpqqVZhBds0hvBR8zbLCG4"},
  {"code":"RCPI5779","file_id":"1Q0RwP9caWu4HJRMmeL5CniBPrMZALfz8"},
  {"code":"RCPI5782","file_id":"1jUFeR3Wz65fws8kUwlWIgnwtPJLSp4waQAlDyfuz3JI"},
  {"code":"RCPI5786","file_id":"111plX8IC-nvIFKK9ftI3LSQxYD4NDTphCdoT2hIZhKs"},
  {"code":"RCPI5790","file_id":"1TbbTTBK0s-j8RWzcDlHp3H-hUsphWY216ILh8gsvAXk"},
  {"code":"RCPI5918","file_id":"1dyUU6nj-CY2KnImShWqAmYbxnkOL5Rzr1mdZ_KoiDmU"},
  {"code":"RCPI5928","file_id":"1X880n7LjeFh3kmepR4xuOsK_ImMXjW4c9Q3h3E6Ankc"},
  {"code":"RCPI5952","file_id":"1UIUW-TymKEUDKKaya9-hlo5oMmVLWXe6gmaw7HLn8tk"},
  {"code":"RCPI5956","file_id":"1FUjFeMLsTNgftQE2p7lpg3CX9K3GuALglY2QE4JsRgI"},
  {"code":"RCPI5985","file_id":"11M8D3fsK5vIQD16x0e9wR1UdxHCxB7tNfovGQsWnK7E"},
  {"code":"RCPI5987","file_id":"1be12J_65Q1a2gEFkMBLzbsKu5hyiWbAmYU3lXMolJZI"},
  {"code":"RCPI5988","file_id":"1cs18CkR2XfRwrQntylNB0PlffLhpSLu53-Gvt0AVsWA"},
  {"code":"RCPI5991","file_id":"1HxAvHorRAR2y2zeZ325LuAt8CvaAJEkbOHenom3XpVI"},
  {"code":"RCPI6003","file_id":"1tyC3wQSLjVT1hdPwwhQIGqm0SWTLOS_-6TzTDMLtX_4"},
  {"code":"RCPI6007","file_id":"1sq1I3GC3CJBOrAh_5yZyf5qz54XlhNAcTQmm9BFgmC0"},
  {"code":"RCPI6008","file_id":"1CYm1kF6wC9yerBUtO26B8HNAr7s9R6yAY6v9WQjZ7A8"},
  {"code":"RCPI6040","file_id":"1HogvH6yU-ege_pcQrF1RnLiDwGQb0dwnfOaiM0w_aQw"},
  {"code":"RCPI6042","file_id":"1cBaFtJqhjphyD5OlQlzi4ea-zN3HyPKWmZaejsCCvTA"},
  {"code":"RCPI6043","file_id":"1hPQv1WLbf0DjI1iPRE69edGFpO91cLaAp8wwyYFT0u8"},
  {"code":"RCPI6044","file_id":"1AnetOq19J6deNqHh3WWjCQdze5L0lbscsxFkzn95qqU"},
  {"code":"RCPI6045","file_id":"1M7B8vBEEZ9qNggQ-4efCX14j73wQE2DLdJv4Vv43ZaY"},
  {"code":"RCPI6047","file_id":"1HwK_UcBDG9Rs53FrKvJh9cIl02ybAWCHzjPKEn4_3Mo"},
  {"code":"RCPI6061","file_id":"1xxsW8Or-naLZqQhdKEP4kjFI46j5xsnWOfp_beesRLQ"},
  {"code":"RCPI6087","file_id":"1HrvmhGs9jt1Mb9ZH7CLk6eMP3qih59WimvNn6dAP3iM"},
  {"code":"RCPI6088","file_id":"1MfeV_ce51F3qeyU15LvqToYSKGotMugqtyxuVSajKmQ"},
  {"code":"RCPI6107","file_id":"11JvZ7Gbp19jJ7zgy_oF_MxR3orcYMclWn5Blkk2jQmA"},
  {"code":"RCPI6113","file_id":"151-jNJsrnoPMiJpyT_aR7V_36eJS68uh_JPQAkXT85I"},
  {"code":"RCPI6115","file_id":"11cr0mqkAozAZ2XdVln7l0Dxyj3_XtqpvJ34Fy444oJc"},
  {"code":"RCPI6125","file_id":"1ECEWNQWuwCiUOxXGzEVlVS47w6a7qTHupfWNx3tnZC8"},
  {"code":"RCPI6126","file_id":"1wa9j_hYfBjiDwiS0MY41IPbdRHAmoNwFGFfVYbJO5Qk"},
  {"code":"RCPI6129","file_id":"1rcQ4PbeUf7yYn3ZVcAgSyPwa9I7XExXhPwZEXERXaNE"},
  {"code":"RCPI6161","file_id":"1VN9KB8MAjhFn3FAla-gz5YFE5UcFF80E2lMjL9mtQMg"},
  {"code":"RCPI6163","file_id":"1EB8j3PeDXq31R7VuP6FAmSn4_lT7cM1FMGyWoC_7bx8"},
  {"code":"RCPI6176","file_id":"1v2NVLXU04g5OGp1oyPA3Mt6EqmTt-iA5juXXQwR-adg"},
  {"code":"RCPI6177","file_id":"1644yM0twwe77xHUnC2KVvJX_qzS87IrjnW2FUbHTO4w"},
  {"code":"RCPI6178","file_id":"1DzvqL6IYJ7eZ3J5PAYQLVTW5DMblRJUmoxKFGiqoMkk"},
  {"code":"RCPI6179","file_id":"1siuPZW8OVrs8z143a8eGrVGvyaW11UerAc9lGHjotWI"},
  {"code":"RCPI6180","file_id":"1KDIpla1KWfAlgPzZY6DR7qPHs7hyjpOThD8xI-rmvmk"},
  {"code":"RCPI6181","file_id":"1KDIpla1KWfAlgPzZY6DR7qPHs7hyjpOThD8xI-rmvmk"},
  {"code":"RCPI6189","file_id":"1gS22n3_e-WvtMDo-SflsRPblkjnB0ODlLAcFoz0HS1I"},
  {"code":"RCPI6192","file_id":"19hy5EkhwaNrkjya67vuQFT5Tx-uppm6Er67j9KNClFY"},
  {"code":"RCPI6194","file_id":"1bJ70aC3LaxMu7Zn7AXVTRYIomB5uks01jY1hX2aTTtw"},
  {"code":"RCPI6198","file_id":"1XCG_7f0CT8WrVjZwSskfk7Wv0IHw2Y8minOFPo-DCOc"},
  {"code":"RCPI6200","file_id":"1pWkf3R4Hs9QsGQSjZuAzFWwhCFhpit13rVLotCMz5O8"},
  {"code":"RCPI6233","file_id":"1u1-JwIpt-uHopZarpk4K1Xxuhgs-Rb811xVYTTLGOTM"},
  {"code":"RCPI6234","file_id":"1Ic68UUR5cAOixWZHKSILGjyOL1rJBH41yK8AFkrD18M"},
  {"code":"RCPI6239","file_id":"1NSmDr0d09v3SDggvktvcFJL1uY7cAB656IW1HXHioXY"},
  {"code":"RCPI6241","file_id":"1iQHeW3NfPJ8bX50w6ueNx6RaSr7U45O09ngerMrFvzs"},
  {"code":"RCPI6264","file_id":"1TN3gkPYuTRi039LTJwIr_9JO_n9reEfo"},
  {"code":"RCPI6265","file_id":"1HnGP0DAO0lfEWaygDBjxKxb6eJhVwGlf"},
  {"code":"RCPI6274","file_id":"1QvRAdFfzaAlUUl3Ba_-HKKD8H3pMJ21509baQkQXB_I"},
  {"code":"RCPI6275","file_id":"1u98N1TGt4drvR1IoFJTb_OH2ny5B6lrLRdqLxSpwayk"},
  {"code":"RCPI6285","file_id":"1xqKvOMgpEK2cI77HY_h3aXMJ1izwA3ZXnsgHnCkRdGs"},
  {"code":"RCPI6294","file_id":"1xobHqtHWs3R5PGF4pIP9Td-_WAUD3SSAgCsOKKdkvAk"},
  {"code":"RCPI6295","file_id":"1p2Wb9TsFD_nh8UEsPJbjATOdIK3tf2wJw0Hczmi08bA"},
  {"code":"RCPI6360","file_id":"1byhDmHWJqy_DANjKnMnXvB-8aQciuP6BheLXavc7XOs"},
  {"code":"RCPI6370","file_id":"1uGEQqynq4604jCHpzajN2TmzJp0enZEjMnaa7kcHmH4"},
  {"code":"RCPI6371","file_id":"1KaC1h29atW44jmQn-DA-gkCMeGn52zoRiVp1UauOYMQ"},
  {"code":"RCPI6372","file_id":"1WeN3lnRVeov9YVyuR-mXDMZ6nT-LOrfQD7qpJUbuTNU"},
  {"code":"RCPI6373","file_id":"1Rj0YIIQJNPARmxenViFUhntA0q_YngBJe2OindtqlfM"},
  {"code":"RCPI6390","file_id":"1svhnu4gRx8z5Iq1LwpSEPqHrCUCkGvBvdO7wYWJJ9vg"},
  {"code":"RCPI6397","file_id":"1y-BzxISryyy7Q_L1n6cxf4muo0y2eyqZceZ8mtLmz2M"},
  {"code":"RCPI6414","file_id":"1PRTZnCoDkFmkCk_mrwee6Qoz2jdOePb6JZXNp8x7cQI"},
  {"code":"RCPI6419","file_id":"1pVNnAuJQx-98D3wnuvov_SUn2oDvb26SHOnzgD-VBo4"},
  {"code":"RCPI6436","file_id":"10ftbH2PCgDToK67fO64d3FZ-g3scAj8P8VjxXhKyQjA"},
  {"code":"RCPI6511","file_id":"1UpoMES7G1W_fZsRIC5Q8lo30U2jUWfZLvwIGUdmfvKE"},
  {"code":"RCPI6542","file_id":"1QGj6R_d1xSt01K4b-TqN4jt_Tga5zvlDmP7Ir6WrK44"},
  {"code":"RCPI6591","file_id":"1I2LuVKbhm6E_p15g4MhVhAmVZ2mFTzDaf38c0jLZLzQ"},
  {"code":"RCPI6607","file_id":"1nvcgNtUFBAQt7Et72vaqTFsY8XUrAMjAAHKBpldswvI"},
  {"code":"RCPI6608","file_id":"1N9B_40mQABjQlEZpwV9xcYSJLCf_sDQToQvVNcZI4xs"},
  {"code":"RCPI6612","file_id":"1gVwk01IlWH6S3OasEyzNAwXN73OthXH0D2cGqcDq36M"},
  {"code":"RCPI6629","file_id":"1jZ-8561ElHcuvjXgSziocHh06dlcSYPxHCA8RfLZenA"},
  {"code":"RCPI6630","file_id":"1vD0LWcCwbs9m8yjMVLOT0Cl5Eo1rD6PNwQnXIKDFFbk"},
  {"code":"RCPI6631","file_id":"1ywO8LGLH9E2fIu9JAb7oIGnk0qvYJCsjodyZqGaZzjA"},
  {"code":"RCPI6632","file_id":"1ei579970JnBZ-2CsDbr0FEGdIModghTDrnCDTVaB_yE"},
  {"code":"RCPI6633","file_id":"12elx09hD-58Kp05Vm2LlzhHLQ1uoUtLa5-oXc55XNr4"},
  {"code":"RCPI6634","file_id":"17RWF6tP6P636ZRLMs1QJaylbGpJMAXMdtaXiG9uKZVg"},
  {"code":"RCPI6667","file_id":"1uprsCSTTG5uUAcok4aaYj8OZQaPPueE5aBBbLaIvC5Y"},
  {"code":"RCPI6668","file_id":"1iFqPdY5pSth18q_L1wPpSP8hEGjV8hGIo7aQoPVlG2I"},
  {"code":"RCPI6669","file_id":"100XcWlN-aZCcLK2weHhynqTrKHNCoXdcDfL-1IlatuA"},
  {"code":"RCPI6734","file_id":"1pKh0iT1zo2WQgDaUBnG2xqvGYUOJrskT"},
  {"code":"RCPI6762","file_id":"1ELV5kt2DwFJ2r2Sxlc-GakFmgfkqMGqNO7kIpZ9G7gI"},
  {"code":"RCPI6783","file_id":"15ZiB14KzJcpfOep5Mvwdt-e8mCCIxxfEKGSrPGK4WqM"},
  {"code":"RCPI6785","file_id":"12Do0bjO2-Tt4o6371LI70Ty4iowpkwJBJWRcTniga9A"},
  {"code":"RCPI6786","file_id":"15g_jZYA32aCswOxDX6jkTjTOysQNTkHO8IIAynam5_U"},
  {"code":"RCPI6794","file_id":"1CNEfcMfRrfo40aJLavspWr920Mx6qOiwnFU_ECFAvvw"},
  {"code":"RCPI6849","file_id":"1JTHCJPyOqNbYKQU-08WmFyGoz7ySO-4hhaPfHx9hPVQ"},
  {"code":"RCPI6868","file_id":"1btbn0AeAsWhG__y3sM1_c3Syl-BpJrouHEuy8ngWM5k"},
  {"code":"RCPI6869","file_id":"1zn9BwJ5V_9a7i-Sc4yAsKlBLIojXl4fiymw10ebbsuo"},
  {"code":"RCPI6888","file_id":"1ZDHVjG7EXtniOg71--I7ZEwH20MajooBZQPpggSYJZA"},
  {"code":"RCPI6889","file_id":"1QSyGuXoVZDO7GnPP8v-s1Oix92_cnn0MJaPbcdhsed4"},
  {"code":"RCPI6890","file_id":"1wgiRanZ6ddPGNnH2tTsNk2Qe7RU6QVspdl7tvYgE0Fg"},
  {"code":"RCPI6891","file_id":"1RefdICJgSJc_60fvCKxBkS7XSIP5CuYkZyE-0pevXbE"},
  {"code":"RCPI6908","file_id":"14AVZrt0dWj80Aa0ZoyNpMBG_Iq1LcA_ahJEYgxbZbs4"},
  {"code":"RCPI6942","file_id":"1IW6-KFl0wd4_a6hL8pCnxn__TfGO0DCf5HT5daCRkq0"},
  {"code":"RCPI6944","file_id":"1MqXUpF9nGnA9QQWnA6FIBba2pSNzufpqUAbnDVejv_E"},
  {"code":"RCPI6945","file_id":"1b2onOoyMPWvzs7KV326-tr2sKIcEj3ELgj-UJVrvpTo"},
  {"code":"RCPI6975","file_id":"11jcqrh6OGLtzdwTEZAEzDOyQu3CJyhT052R23PEuX1w"},
  {"code":"RCPI6992","file_id":"1q5YSvt8SsxQ629GcFRtGpApeoJSzn1cwl1npdmt0vEw"},
  {"code":"RCPI7004","file_id":"19uuSVsHFF6b6uPp9xciJA1lzkLj4XA9_7ZcNNXCqdzw"},
  {"code":"RCPI7029","file_id":"1kY2DTgGYLU-TPJdM5SDPcUqO0nLk0DjUijLri7n2TiA"},
  {"code":"RCPI7051","file_id":"1NnJn29kkg4_b6Ua6ezuJd81FdslezcS32b-FnxtHS6E"},
  {"code":"RCPI7072","file_id":"1adkpo79oE9d7DalnmeEb-BBzMikhaJhJBiN_SAi6OSQ"},
  {"code":"RCPI7073","file_id":"13R9jVmNWdGPKsyos3Df-CLs06dEcwKq6"},
  {"code":"RCPI7081","file_id":"102WtD-3yXRFUXTcReXQv6elu1PS31qiIxt-5IeLorzU"},
  {"code":"RCPI7123","file_id":"1AxwJ7oNSiBujucyfDMbgH1rMTc0y317t"}
]

log(`${scripts.length} TBD scripts → single parallel() call, Workflow engine caps concurrency automatically`)

phase('Detect')

const allResults = await parallel(scripts.map(script => () =>
  agent(
    `Detect the narrative base and Q1% for TAB script ${script.code}.

1. Use ToolSearch with query "select:mcp__claude_ai_Google_Drive__read_file_content" to load the Drive tool
2. Call mcp__claude_ai_Google_Drive__read_file_content with file_id: ${script.file_id}
3. Write the returned fileContent to /tmp/${script.code}.txt using the Write tool
4. Run via Bash: python3 /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/tools/detect_script.py < /tmp/${script.code}.txt
5. Parse the JSON output and return {code, base, q1_pct}

If Drive fetch fails or detection errors: return {code: "${script.code}", base: "error", q1_pct: null}`,
    {
      label: script.code,
      phase: 'Detect',
      schema: SINGLE_RESULT_SCHEMA
    }
  )
))

const detected = allResults.filter(Boolean).filter(r => r.base !== 'error')
const errors = allResults.filter(Boolean).filter(r => r.base === 'error')
log(`Detection complete: ${detected.length}/${scripts.length} detected, ${errors.length} errors, ${scripts.length - allResults.filter(Boolean).length} nulls`)

phase('Update')

const updateResult = await agent(
  `Update the TAB Beat Evaluator inventory with detection results and re-upload to Google Sheet.

Detection results (${allResults.filter(Boolean).length} items):
${JSON.stringify(allResults.filter(Boolean))}

Steps:
1. Read /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/inventory.json
2. For each result where base is NOT "error": find the matching row by "code" field, set row.base = result.base and row.q1_pct = result.q1_pct
3. Write the updated array back to /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/data/inventory.json
4. Run: python3 /Users/abhiwadhwa/Documents/TAB-Project/beat_evaluator/tools/upload_inventory.py
5. Report: how many rows updated, upload success/fail, any errors.`,
  { label: 'update-inventory', phase: 'Update' }
)

return {
  total: scripts.length,
  detected: detected.length,
  errors: errors.map(r => r.code),
  update: updateResult
}