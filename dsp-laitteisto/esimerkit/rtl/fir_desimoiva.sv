`include "kertoimet.svh"

// @alku kuvaus
// Desimoiva FIR yhdellä kertojalla: N kerrointa, desimointi M. Näytteet
// kirjoitetaan rengaspuskuriin sitä mukaa kuin niitä tulee. Joka M:s
// näyte käynnistää laskennan, jossa yksi kertoja-kertymä käy kertoimet
// läpi N jaksossa. Laskennan aikana saapuvat näytteet menevät
// puskurissa eteenpäin eivätkä sotke käynnissä olevaa summaa, joten
// sisääntulo ei pysähdy, kunhan M näytteen väliin mahtuu N + 1 jaksoa.
// Puskuri on muisti, jossa on tahdistettu luku, joten se sijoittuu
// lohko-RAMiin. Tulos on bitilleen sama kuin suoran suotimen joka M:s
// ulostulo.
module fir_desimoiva #(
  parameter int N      = 15,
  parameter int M      = 2,
  parameter int DW     = 16,
  parameter int KW     = 16,
  parameter int SIIRTO = 14,
  parameter logic [N*KW-1:0] K = `KANAVA_KERTOIMET
) (
  input  logic                 clk,
  input  logic                 nollaus,
  input  logic                 s_valid,
  output logic                 s_ready,
  input  logic signed [DW-1:0] s_data,
  output logic                 m_valid,
  input  logic                 m_ready,
  output logic signed [DW-1:0] m_data
);
  // @loppu kuvaus
  localparam int PW = DW + KW;
  localparam int AW = PW + $clog2(N);
  localparam int CW = $clog2(N);
  localparam int RW = $clog2(N + M);         // rengaspuskurin osoite
  localparam int VW = $clog2(M);

  // @alku muisti
  // Rengaspuskuri: yksi kirjoitus- ja yksi lukuportti, molemmat
  // tahdistettuja. Luettu näyte on käytössä osoitetta seuraavalla
  // jaksolla, joten osoite annetaan jaksoa ennen kertolaskua.
  logic signed [DW-1:0] rengas [2**RW];
  logic signed [DW-1:0] luettu;
  logic [RW-1:0]        kirjoitus;           // seuraava vapaa paikka
  logic [RW-1:0]        lukuos;
  logic                 ota;
  always_ff @(posedge clk) begin
    luettu <= rengas[lukuos];
    if (ota) rengas[kirjoitus] <= s_data;
  end
  // @loppu muisti

  logic [RW-1:0]        kanta;               // laskennan uusin näyte
  logic [VW-1:0]        vaihe;               // 0: tämä näyte käynnistää
  logic                 laskee;
  logic [CW-1:0]        kerroin;
  logic [CW-1:0]        maara, raja;         // näytteitä nollauksen jälkeen
  logic signed [DW-1:0] uusin, nayte;
  logic signed [AW-1:0] acc, seuraava;
  logic signed [PW-1:0] tulo;
  logic signed [DW-1:0] y;

  // Viimeinen kertolasku kirjoittaa tuloksen ulostulorekisteriin, jos
  // edellinen tulos on luettu; muuten laskenta odottaa.
  logic viimeinen, valmistuu, kaynnistaa, etenee;
  assign ota        = s_valid && s_ready;
  assign viimeinen  = laskee && kerroin == CW'(N - 1);
  assign valmistuu  = viimeinen && (!m_valid || m_ready);
  assign kaynnistaa = ota && vaihe == '0;
  assign etenee     = laskee && !viimeinen;

  // @alku laskenta
  // Näyte, joka käynnistäisi uuden laskennan, odottaa edellisen loppuun.
  // Muut näytteet otetaan vastaan aina.
  assign s_ready = !(vaihe == '0 && laskee);

  // Ensimmäinen tulo käyttää käynnistänyttä näytettä suoraan
  // rekisteristä; muut luetaan muistista jaksoa aiemmin. Muistia ei voi
  // nollata, joten nollauksen jälkeen kirjoittamattomat paikat luetaan
  // nollina (raja).
  assign lukuos = kanta - RW'(kerroin) - RW'(etenee);
  assign nayte  = kerroin == '0   ? uusin
                : kerroin <= raja ? luettu : '0;
  assign tulo     = $signed(K[kerroin*KW +: KW]) * nayte;
  assign seuraava = acc + AW'(tulo);
  // @loppu laskenta

  always_ff @(posedge clk)
    if (nollaus) begin
      kirjoitus <= '0;
      vaihe     <= '0;
      maara     <= '0;
      laskee    <= 1'b0;
      m_valid   <= 1'b0;
    end else begin
      if (m_valid && m_ready) m_valid <= 1'b0;
      if (ota) begin                         // näyte puskuriin
        kirjoitus <= kirjoitus + 1'b1;
        vaihe     <= vaihe == VW'(M - 1) ? '0 : vaihe + 1'b1;
        if (maara != CW'(N - 1)) maara <= maara + 1'b1;
      end
      if (kaynnistaa) begin                  // uusi summa
        kanta   <= kirjoitus;
        uusin   <= s_data;
        raja    <= maara;
        kerroin <= '0;
        acc     <= '0;
        laskee  <= 1'b1;
      end else if (valmistuu) begin          // viimeinen tulo ja tulos
        m_data  <= y;
        m_valid <= 1'b1;
        laskee  <= 1'b0;
      end else if (etenee) begin
        acc     <= seuraava;                 // yksi MAC jaksossa
        kerroin <= kerroin + 1'b1;
      end
    end

  kavenna #(.IW(AW), .OW(DW), .SIIRTO(SIIRTO)) u_kavenna (seuraava, y);
endmodule
