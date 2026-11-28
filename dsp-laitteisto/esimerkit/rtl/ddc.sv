// @alku liitanta
// Digitaalinen alasmuunnin: reaalinen näytevirta sekoitetaan
// kantataajuudelle, desimoidaan kahdeksalla (CIC) ja vielä kahdella
// (kanavasuodin). Ulostulo on I ja Q Q1.15-muodossa näytetaajuudella
// fs / 16. Asema valitaan taajuussanalla kuten oskillaattorissa.
module ddc #(
  parameter int DW = 12,                     // sisääntulo Q1.11
  parameter int PW = 24,                     // taajuussanan leveys
  parameter int OW = 16,                     // ulostulo Q1.15
  parameter     TAULUKKO = "rtl/nco_sini.hex"
) (
  input  logic                 clk,
  input  logic                 nollaus,
  input  logic [PW-1:0]        taajuussana,
  input  logic                 s_valid,
  output logic                 s_ready,
  input  logic signed [DW-1:0] s_data,
  output logic                 m_valid,
  input  logic                 m_ready,
  output logic signed [OW-1:0] m_i,
  output logic signed [OW-1:0] m_q
);
  // @loppu liitanta

  // @alku oskillaattorit
  // Kosini on sini, jonka vaihe alkaa neljänneskierroksesta. Molemmat
  // etenevät vain, kun sekoitin ottaa näytteen, joten ne pysyvät
  // tahdissa keskenään ja sisääntulon kanssa.
  logic                 lo_valid, lo_valid_q, lo_ready;
  logic signed [DW-1:0] kosini, sini;
  nco #(.PW(PW), .OW(DW), .ALKU(PW'(1) << (PW - 2)), .TAULUKKO(TAULUKKO))
    u_kosini (.clk, .nollaus, .taajuussana, .m_valid(lo_valid),
              .m_ready(lo_ready), .m_data(kosini));
  nco #(.PW(PW), .OW(DW), .TAULUKKO(TAULUKKO))
    u_sini (.clk, .nollaus, .taajuussana, .m_valid(lo_valid_q),
            .m_ready(lo_ready), .m_data(sini));
  // @loppu oskillaattorit

  // @alku sekoitin
  // Kahden virran liitos: tulo lasketaan, kun sekä näyte että
  // oskillaattorin arvo ovat tarjolla ja seuraava vaihe ottaa vastaan.
  logic                   mix_valid, mix_ready, eteen, ota;
  logic signed [2*DW-1:0] tulo_i, tulo_q;
  logic signed [DW-1:0]   mix_i, mix_q;
  assign eteen    = !mix_valid || mix_ready;
  assign ota      = s_valid && lo_valid && eteen;
  assign s_ready  = lo_valid && eteen;
  assign lo_ready = s_valid && eteen;

  always_ff @(posedge clk)
    if (nollaus) mix_valid <= 1'b0;
    else if (eteen) begin
      if (ota) begin
        tulo_i <= s_data * kosini;
        tulo_q <= -(s_data * sini);          // exp(-jwn): Q = -x sin
      end
      mix_valid <= ota;
    end

  // Q2.22 -> Q1.11: sama pyöristys ja saturaatio kuin suotimissa.
  kavenna #(.IW(2*DW), .OW(DW), .SIIRTO(DW - 1)) u_kav_i (tulo_i, mix_i);
  kavenna #(.IW(2*DW), .OW(DW), .SIIRTO(DW - 1)) u_kav_q (tulo_q, mix_q);
  // @loppu sekoitin

  // @alku haarat
  // I- ja Q-haara ovat samat lohkot samoilla kättelysignaaleilla, joten
  // ne etenevät jakso jaksolta yhdessä: yhden haaran ready ja valid
  // kelpaavat molemmille.
  logic                 cic_valid, cic_ready;
  logic signed [OW-1:0] cic_i, cic_q;
  /* verilator lint_off PINCONNECTEMPTY */
  cic #(.BIN(DW), .BOUT(OW)) u_cic_i (.clk, .nollaus,
    .s_valid(mix_valid), .s_ready(mix_ready), .s_data(mix_i),
    .m_valid(cic_valid), .m_ready(cic_ready), .m_data(cic_i));
  cic #(.BIN(DW), .BOUT(OW)) u_cic_q (.clk, .nollaus,
    .s_valid(mix_valid), .s_ready(), .s_data(mix_q),
    .m_valid(), .m_ready(cic_ready), .m_data(cic_q));

  fir_desimoiva #(.DW(OW)) u_kanava_i (.clk, .nollaus,
    .s_valid(cic_valid), .s_ready(cic_ready), .s_data(cic_i),
    .m_valid, .m_ready, .m_data(m_i));
  fir_desimoiva #(.DW(OW)) u_kanava_q (.clk, .nollaus,
    .s_valid(cic_valid), .s_ready(), .s_data(cic_q),
    .m_valid(), .m_ready, .m_data(m_q));
  /* verilator lint_on PINCONNECTEMPTY */
  // @loppu haarat

`ifndef SYNTHESIS
  // Simulaatiossa tarkistetaan, että haarat todella ovat tahdissa.
  always_ff @(posedge clk)
    if (!nollaus) begin
      assert (lo_valid == lo_valid_q);
      assert (u_cic_q.m_valid == cic_valid);
      assert (u_kanava_q.m_valid == m_valid);
    end
`endif
endmodule
