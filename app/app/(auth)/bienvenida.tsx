import { View, Text, TouchableOpacity, Image } from 'react-native';
import { useRouter } from 'expo-router';
import { GlassCard } from '../../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';

export default function BienvenidaScreen() {
  const router = useRouter();

  return (
    <View className="flex-1 bg-fondo p-8 justify-center">
      <View className="items-center mb-12">
        <View className="mb-4">
          <Image 
            source={require('../../assets/logo.png')} 
            style={{ width: 120, height: 120 }}
            className="rounded-3xl"
            resizeMode="contain"
          />
        </View>
        <Text className="text-white text-4xl font-black tracking-tight text-center">
          NakuySystem
        </Text>
        <Text className="text-[#00e5ff] text-xl font-bold tracking-[4px] mt-1">
          ✕ BIOPLAS
        </Text>
        <Text className="text-gray-500 text-sm mt-4 text-center">
          Control inteligente de agua de alta precisión
        </Text>
      </View>

      <Text className="text-gray-400 text-center mb-8 font-medium">
        ¿Qué deseas hacer hoy?
      </Text>

      <View className="gap-y-4">
        <TouchableOpacity 
          onPress={() => router.push('/login')}
          className="active:scale-95 transition-transform"
        >
          <GlassCard className="flex-row items-center p-5 border-l-4 border-primary">
            <View className="bg-primary/10 p-3 rounded-2xl mr-4">
              <Ionicons name="person-outline" size={24} color="#00e5ff" />
            </View>
            <View className="flex-1">
              <Text className="text-white font-bold text-lg">Iniciar Sesión</Text>
              <Text className="text-gray-500 text-xs">Accede a tu cuenta existente</Text>
            </View>
            <Ionicons name="chevron-forward" size={20} color="#333" />
          </GlassCard>
        </TouchableOpacity>

        <TouchableOpacity 
          onPress={() => router.push('/registro')}
          className="active:scale-95 transition-transform"
        >
          <GlassCard className="flex-row items-center p-5 border-l-4 border-verde">
            <View className="bg-verde/10 p-3 rounded-2xl mr-4">
              <Ionicons name="person-add-outline" size={24} color="#10b981" />
            </View>
            <View className="flex-1">
              <Text className="text-white font-bold text-lg">Crear Cuenta</Text>
              <Text className="text-gray-500 text-xs">Crea una cuenta nueva</Text>
            </View>
            <Ionicons name="chevron-forward" size={20} color="#333" />
          </GlassCard>
        </TouchableOpacity>
      </View>

      <TouchableOpacity 
        onPress={() => router.replace('/splash')}
        className="mt-12 items-center"
      >
        <Text className="text-gray-600 font-medium">← Regresar</Text>
      </TouchableOpacity>
    </View>
  );
}
