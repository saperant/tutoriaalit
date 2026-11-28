// Synteesikääre alasmuunninketjulle ja FFT:lle samalla periaatteella
// kuin kaare.sv: sisääntulot siirretään sisään sarjamuotoisesti ja
// ulostulon bitit taitetaan XOR:lla kahdeksaan nastaan.
module kaare_ketju #(
  parameter int TOTEUTUS = 0           // 0 ddc, 1 fft_iter
) (
  input  logic       clk,
  input  logic       nollaus,
  input  logic       sarja,
  input  logic       s_valid,
  output logic       s_ready,
  output logic       m_valid,
  input  logic       m_ready,
  output logic [7:0] ulos
);
  logic [35:0] sisaan;                 // taajuussana ja näyte tai re, im
  always_ff @(posedge clk) sisaan <= {sisaan[34:0], sarja};

  logic signed [15:0] a, b;            // I ja Q tai re ja im
  if (TOTEUTUS == 0) begin : g_ddc
    ddc u_ddc (.clk, .nollaus, .taajuussana(sisaan[35:12]), .s_valid,
      .s_ready, .s_data(sisaan[11:0]), .m_valid, .m_ready, .m_i(a),
      .m_q(b));
  end else begin : g_fft
    fft_iter u_fft (.clk, .nollaus, .s_valid, .s_ready,
      .s_re(sisaan[31:16]), .s_im(sisaan[15:0]), .m_valid, .m_ready,
      .m_re(a), .m_im(b));
  end

  always_comb begin
    ulos = '0;
    for (int i = 0; i < 16; i++) begin
      ulos[i % 8] = ulos[i % 8] ^ a[i];
      ulos[(i + 3) % 8] = ulos[(i + 3) % 8] ^ b[i];
    end
  end
endmodule
