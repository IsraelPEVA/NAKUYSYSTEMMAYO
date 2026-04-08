import { View, Text, TouchableOpacity } from 'react-native';
import { useGlobalStore } from '../store/useGlobalStore';
import { useEffect } from 'react';

const GaugePlaceholder = ({ pct, nivel }: { pct: number; nivel: number }) => (
  <View className="w-52 h-52 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full items-center justify-center border-8 border-[#1a1a1a]">
    <Text className="text-3xl font-bold text-white">{nivel.toFixed(0)}L</Text>
    <Text className="text-xl text-white">{Math.round(pct)}%</Text>
  </View>
);

export default function HomeScreen() {
  const { pct, nivel, flujo, conectado, fetchNivel, modo_real, setModoReal } = useGlobalStore();

  useEffect(() => {
    if (modo_real) fetchNivel();
  }, [modo_real]);

  return (
    <View className="flex-1 bg-[#0d0d0d] p-4">
      <Text className="text-white text-xl font-bold mb-4">NakuySystem</Text>
      <GaugePlaceholder pct={pct} nivel={nivel} />
      <Text className="text-white mt-4 text-center text-lg">Flujo: {flujo.toFixed(1)} lpm</Text>
      <Text className="text-white text-center text-lg">{conectado ? '🟢 Conectado' : '🔴 Desconectado'}</Text>
      
      <TouchableOpacity 
        className="bg-[#00e5ff] p-4 mt-8 rounded-lg"
        onPress={() => setModoReal(!modo_real)}
      >
        <Text className="text-black font-bold text-xl text-center">
          {modo_real ? 'Modo Simulación' : 'Modo Real'}
        </Text>
      </TouchableOpacity>
    </View>
  );
}

