// @alku liitanta
// Iteratiivinen radix-2-FFT: yksi perhonen, N sanan muisti ja
// kiertokertoimet ROMissa. Kehys ladataan muistiin bittikäänteiseen
// järjestykseen, lasketaan paikallaan log2(N) vaiheessa ja puretaan
// luonnollisessa järjestyksessä. Jokainen vaihe jakaa kahdella, joten
// tulos on DFT / N ja leveys pysyy DW:nä. Näytteet Q1.15.
module fft_iter #(
  parameter int N  = 64,
  parameter int DW = 16,                     // reaali- ja imaginaariosa
  parameter int KW = 16,                     // kiertokertoimet Q1.15
  parameter     KERTOIMET = "rtl/fft_kertoimet.hex"
) (
  input  logic                 clk,
  input  logic                 nollaus,
  input  logic                 s_valid,
  output logic                 s_ready,
  input  logic signed [DW-1:0] s_re,
  input  logic signed [DW-1:0] s_im,
  output logic                 m_valid,
  input  logic                 m_ready,
  output logic signed [DW-1:0] m_re,
  output logic signed [DW-1:0] m_im
);
  // @loppu liitanta
  localparam int LN = $clog2(N);             // vaiheita
  localparam int SW = $clog2(LN);
  localparam int TW = DW + KW + 1;           // w b: Q2.30 kahden tulon summa
  localparam int AW = TW + 1;                // a + w b

  // @alku muisti
  // Muistissa on yksi lukuportti ja yksi kirjoitusportti, molemmat
  // tahdistettuja: tällaisen työkalu sijoittaa lohko-RAMiin.
  logic [2*DW-1:0] muisti [N];
  logic [2*DW-1:0] luku, kdata;
  logic [LN-1:0]   lukuos, kirjos;
  logic            kirjoita;
  always_ff @(posedge clk) begin
    luku <= muisti[lukuos];
    if (kirjoita) muisti[kirjos] <= kdata;
  end

  logic [2*KW-1:0] rom [N/2];
  initial $readmemh(KERTOIMET, rom);
  // @loppu muisti

  typedef enum logic [1:0] {LATAA, LASKE, HAE, PURA} tila_t;
  tila_t tila;

  // @alku osoitteet
  // Laskuri c käy vaiheen perhoset läpi. Parin osoitteet saadaan
  // lisäämällä c:hen nolla tai ykkönen bitin s kohdalle, ja kerroin on
  // c:n s alinta bittiä siirrettynä taulukon alkuun.
  logic [LN-1:0] laskuri;                    // lataus ja purku
  logic [LN-2:0] c;                          // perhonen vaiheessa
  logic [SW-1:0] s;                          // vaihe
  logic          b_vuoro;                    // 0: luetaan a, 1: b

  function automatic logic [LN-1:0] kaanna(input logic [LN-1:0] i);
    for (int j = 0; j < LN; j++) kaanna[j] = i[LN-1-j];
  endfunction

  function automatic logic [LN-1:0] pari(
      input logic [LN-2:0] i, input logic [SW-1:0] vaihe, input logic b);
    logic [LN-1:0] ala;
    ala  = (LN'(1) << vaihe) - 1'b1;         // s alinta bittiä
    pari = ((LN'(i) & ~ala) << 1) | (LN'(b) << vaihe) | (LN'(i) & ala);
  endfunction

  logic [LN-2:0] kerroinos;
  assign kerroinos = (LN-1)'(c << (SW'(LN - 1) - s));
  // @loppu osoitteet

  // @alku perhonen
  // Liukuhihna: (1) b ja kerroin luettu, (2) neljä tuloa, (3) summat ja
  // kavennus, (4) a' muistiin, (5) b' muistiin. v ja t kuljettavat
  // tiedon siitä, mikä perhonen kussakin vaiheessa on.
  logic signed [DW-1:0] ar, ai, ar2, ai2;
  logic signed [KW-1:0] wr, wi;
  logic signed [TW-1:0] tr, ti;
  logic signed [DW-1:0] ya_re, ya_im, yb_re, yb_im;
  logic signed [DW-1:0] sa_re, sa_im, sb_re, sb_im;
  logic [3:0]           v;
  logic [LN-2:0]        t [4];

  logic signed [DW-1:0] br, bi;
  assign br = $signed(luku[2*DW-1:DW]);
  assign bi = $signed(luku[DW-1:0]);

  logic signed [AW-1:0] a_re, a_im;          // a kertoimen Q-muodossa
  assign a_re = AW'(ar2) <<< (KW - 1);
  assign a_im = AW'(ai2) <<< (KW - 1);
  // Kavennus pudottaa kertoimen murtobitit ja jakaa kahdella.
  kavenna #(.IW(AW), .OW(DW), .SIIRTO(KW)) u_a_re (a_re + AW'(tr), sa_re);
  kavenna #(.IW(AW), .OW(DW), .SIIRTO(KW)) u_a_im (a_im + AW'(ti), sa_im);
  kavenna #(.IW(AW), .OW(DW), .SIIRTO(KW)) u_b_re (a_re - AW'(tr), sb_re);
  kavenna #(.IW(AW), .OW(DW), .SIIRTO(KW)) u_b_im (a_im - AW'(ti), sb_im);

  always_ff @(posedge clk) begin
    if (tila == LASKE && b_vuoro) begin      // a on luettu, b tulossa
      {ar, ai} <= luku;
      {wr, wi} <= rom[kerroinos];
      t[0]     <= c;
    end
    tr  <= TW'(br * wr) - TW'(bi * wi);      // (2) w b
    ti  <= TW'(br * wi) + TW'(bi * wr);
    ar2 <= ar;
    ai2 <= ai;
    if (v[1])                                // (3) summat talteen
      {ya_re, ya_im, yb_re, yb_im} <= {sa_re, sa_im, sb_re, sb_im};
    for (int i = 1; i < 4; i++) t[i] <= t[i-1];
  end
  // @loppu perhonen

  // @alku ohjaus
  logic [2:0] tyhjennys;                     // jaksoja vaiheen lopussa
  logic       laske_lue;
  assign laske_lue = tila == LASKE && tyhjennys == '0;

  always_comb begin
    lukuos   = '0;
    kirjoita = 1'b0;
    kirjos   = '0;
    kdata    = '0;
    unique case (tila)
      LATAA: begin
        kirjoita = s_valid;
        kirjos   = kaanna(laskuri);          // bittikäänteinen lataus
        kdata    = {s_re, s_im};
      end
      LASKE: begin
        lukuos   = pari(c, s, b_vuoro);
        kirjoita = v[2] || v[3];
        kirjos   = v[2] ? pari(t[2], s, 1'b0) : pari(t[3], s, 1'b1);
        kdata    = v[2] ? {ya_re, ya_im} : {yb_re, yb_im};
      end
      default:                               // purku: luetaan edeltä
        lukuos = laskuri + LN'(m_valid && m_ready);
    endcase
  end

  assign s_ready = tila == LATAA;
  assign m_valid = tila == PURA;
  assign m_re    = $signed(luku[2*DW-1:DW]);
  assign m_im    = $signed(luku[DW-1:0]);

  always_ff @(posedge clk)
    if (nollaus) begin
      tila      <= LATAA;
      laskuri   <= '0;
      c         <= '0;
      s         <= '0;
      b_vuoro   <= 1'b0;
      v         <= '0;
      tyhjennys <= '0;
    end else begin
      v <= {v[2:0], laske_lue && b_vuoro};
      unique case (tila)
        LATAA: if (s_valid) begin
          laskuri <= laskuri + 1'b1;
          if (laskuri == LN'(N - 1)) tila <= LASKE;
        end
        LASKE:
          if (tyhjennys != '0) begin         // liukuhihna tyhjenee
            tyhjennys <= tyhjennys - 1'b1;
            if (tyhjennys == 3'd1) begin
              if (s == SW'(LN - 1)) begin
                s    <= '0;
                tila <= HAE;
              end else s <= s + 1'b1;
            end
          end else begin
            b_vuoro <= !b_vuoro;
            if (b_vuoro) begin
              c <= c + 1'b1;
              if (c == (LN-1)'(N/2 - 1)) tyhjennys <= 3'd4;
            end
          end
        HAE: tila <= PURA;                   // ensimmäinen sana luetaan
        PURA: if (m_ready) begin
          laskuri <= laskuri + 1'b1;
          if (laskuri == LN'(N - 1)) tila <= LATAA;
        end
      endcase
    end
  // @loppu ohjaus
endmodule
